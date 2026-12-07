/* 编译期：给 <style> 中所有含 min()/clamp() 的声明注入降级回退（必须从干净基线跑一次）。
 * 每条声明变成三段式：
 *   <prop>: <静态回退>;       ← 老内核(<79)唯一可用：min→首参、clamp→中参；var(NAME,fn) 整体落到纯值
 *   --btfwN-<prop>: <原值>;   ← 自定义属性是纯 token 流，min() 在老内核也能存活（运行时 polyfill 数据源）
 *   <prop>: <原值>;           ← 现代浏览器最终生效（覆盖静态回退）
 * 幂等：重跑时靠「前 60 字符内已有 --btfw 同名声明」跳过；推荐直接 git checkout 后重跑。 */
const fs = require('fs');
const FILE = require('path').join(__dirname, '..', 'index.html');
let html = fs.readFileSync(FILE, 'utf8');

/* 提取 min/clamp(...) 的顶层参数 */
function topArgs(fn) {
  const s = fn.indexOf('(');
  let depth = 1, args = [], cur = '';
  for (let i = s + 1; i < fn.length; i++) {
    const c = fn[i];
    if (c === '(') { depth++; cur += c; }
    else if (c === ')') { depth--; if (depth === 0) { args.push(cur); break; } cur += c; }
    else if (c === ',' && depth === 1) { args.push(cur); cur = ''; }
    else cur += c;
  }
  return args.map(a => a.trim());
}
/* 静态回退值：min→首参，clamp→中参；var(NAME, fn(...)) → 纯值（老内核不认 var） */
function fallbackOf(val) {
  let m = val.match(/(^|[^-\w])(min|clamp)\s*\(/);
  if (!m) return null;
  const name = m[2];
  const fnStart = m.index + m[1].length;
  let depth = 0, end = -1;
  for (let i = fnStart + name.length; i < val.length; i++) {
    if (val[i] === '(') depth++;
    if (val[i] === ')') { depth--; if (depth === 0) { end = i; break; } }
  }
  if (end < 0) return null;
  const fn = val.slice(fnStart, end + 1);
  const args = topArgs(fn);
  if (!args.length) throw new Error('topArgs 空: ' + fn);
  const inner = name === 'min' ? args[0] : (name === 'clamp' ? args[1] : args[args.length - 1]);
  if (!inner) throw new Error('inner 空: ' + fn);
  /* 若该 fn 包在 var(NAME, ...) 里，整个 var 一起换成纯值（老内核不认 var，包装毫无意义） */
  const before = val.slice(0, m.index + m[1].length);
  const vm = before.match(/var\(\s*[-\w]+\s*,\s*$/);
  if (vm) {
    const after = val.slice(end + 1).replace(/^\s*\)/, ''); /* 吃掉 var 的闭括号 */
    return val.slice(0, vm.index) + inner + after;
  }
  return before + inner + val.slice(end + 1);
}

let n = 0;
html = html.replace(/<style[^>]*>([\s\S]*?)<\/style>/g, (block, css) => {
  const out = css.replace(
    /(?<=[;{]\s*)([-a-zA-Z]+)\s*:\s*([^;{}]*(?:min|clamp)\s*\([^;{}]*)(?=[;}\s])/g,
    (all, prop, val, offset) => {
      if (/minmax/.test(val)) return all;
      if (fallbackOf(val) === null) return all;
      /* 幂等：注入产生的原值声明前 60 字符内必有 --btfw 同名声明 */
      const before = css.slice(Math.max(0, offset - 60), offset);
      if (new RegExp('--btfw\\d+-' + prop.replace(/[-]/g, '\\-') + ':').test(before)) return all;
      const fb = fallbackOf(val);
      if (!fb) return all;
      const id = n++;
      return prop + ':' + fb + ';--btfw' + id + '-' + prop + ':' + val + ';' + prop + ':' + val;
    }
  );
  return block.replace(css, out);
});

fs.writeFileSync(FILE, html);
console.log('注入声明数:', n);
