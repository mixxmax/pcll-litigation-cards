/* Floating "download as PDF" button for the PCLL civil litigation Starlight site.
 * Injects a fixed bottom-right pill button on every docs page; clicking it
 * opens the browser print dialog (macOS: "存储为 PDF"). Print CSS in
 * custom.css strips sidebars/nav and compacts the layout.
 * Before printing: force light theme AND open every <details> so collapsed
 * card content is not lost in the PDF; both are restored afterwards. */
(function () {
  var prevTheme = null;
  var closedDetails = [];
  var hiddenNodes = [];

  /* Headings whose sections are internal production noise (revision logs,
   * audit trails) — excluded from every PDF, on every page. Material
   * matrices and open-issue lists are kept deliberately. */
  var REVISION_RE = /处理说明|修订记录|更新记录|修订日志|更新日志|修订留痕|制作说明|历史修订|复审修订|Curation Log|策展留痕/;
  /* Titles enumerating contents (e.g. "审计留痕：材料矩阵、待核事项与历史修订记录")
   * keep their material-matrix / open-issue children — only their noisy
   * subsections are hidden individually. */
  var KEEP_RE = /材料矩阵|待核/;

  function headingLevel(wrapper) {
    var m = wrapper.className.match(/level-h(\d)/);
    return m ? parseInt(m[1], 10) : null;
  }

  function hideRevisionSections() {
    hiddenNodes = [];
    var content = document.querySelector('.sl-markdown-content');
    if (!content) return;
    content.querySelectorAll('.sl-heading-wrapper').forEach(function (wrapper) {
      var level = headingLevel(wrapper);
      if (!level) return;
      var heading = wrapper.querySelector('h1,h2,h3,h4,h5,h6');
      var text = heading.textContent || '';
      /* 审计留痕 sections are self-described internal audit storage
       * ("不入 TOC 主树") — hide them wholesale, including their
       * material-matrix / open-issue subsections. */
      var isAudit = text.indexOf('审计留痕') !== -1;
      if (!isAudit) {
        if (!REVISION_RE.test(text)) return;
        if (KEEP_RE.test(text)) return;
      }
      var node = wrapper;
      while (node) {
        if (node !== wrapper && node.nodeType === 1 &&
            node.classList.contains('sl-heading-wrapper')) {
          var lv = headingLevel(node);
          if (lv && lv <= level) break;
        }
        if (node.nodeType === 1) {
          hiddenNodes.push([node, node.style.getPropertyValue('display'), node.style.getPropertyPriority('display')]);
          node.style.setProperty('display', 'none', 'important');
        }
        node = node.nextSibling;
      }
    });
  }

  function preparePrint() {
    prevTheme = document.documentElement.dataset.theme || null;
    document.documentElement.dataset.theme = 'light';
    closedDetails = [];
    document.querySelectorAll('.sl-markdown-content details:not([open])').forEach(function (d) {
      closedDetails.push(d);
      d.setAttribute('open', '');
    });
    hideRevisionSections();
  }

  function restoreAfterPrint() {
    if (prevTheme) {
      document.documentElement.dataset.theme = prevTheme;
    } else {
      document.documentElement.removeAttribute('data-theme');
    }
    prevTheme = null;
    closedDetails.forEach(function (d) {
      d.removeAttribute('open');
    });
    closedDetails = [];
    hiddenNodes.forEach(function (pair) {
      if (pair[1]) {
        pair[0].style.setProperty('display', pair[1], pair[2]);
      } else {
        pair[0].style.removeProperty('display');
      }
    });
    hiddenNodes = [];
  }

  window.addEventListener('beforeprint', preparePrint);
  window.addEventListener('afterprint', restoreAfterPrint);

  function inject() {
    if (document.querySelector('.pdf-dl-btn')) return;
    if (!document.querySelector('.sl-markdown-content')) return;

    var btn = document.createElement('button');
    btn.className = 'pdf-dl-btn';
    btn.type = 'button';
    btn.title = '打印本页 / 另存为 PDF';
    btn.innerHTML =
      '<svg xmlns="http://www.w3.org/2000/svg" width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="vertical-align:-2px;margin-right:5px"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/></svg>下载 PDF';
    btn.addEventListener('click', function () {
      // Fallback for browsers without beforeprint: prepare now, restore shortly
      // after the dialog closes (afterprint usually handles it first).
      preparePrint();
      window.print();
      setTimeout(restoreAfterPrint, 1200);
    });
    document.body.appendChild(btn);
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', inject);
  } else {
    inject();
  }
})();
