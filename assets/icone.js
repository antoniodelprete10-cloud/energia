/* Radar – QN · icone per le dataviz sull'energia.
   Stile: sagoma piena scura con dettagli a filo chiaro (come l'icona di riferimento della redazione).
   I colori sono variabili CSS, quindi le icone seguono il tema chiaro/scuro. */
(function () {
  "use strict";
  var D = 'style="fill:var(--ink)"';
  var L = 'style="fill:none;stroke:var(--bg);stroke-linecap:round;stroke-linejoin:round"';
  var LF = 'style="fill:var(--bg)"';
  var M = 'style="fill:var(--grey)"';
  var MS = 'style="fill:none;stroke:var(--grey);stroke-linecap:round"';
  var K = 'style="fill:none;stroke:var(--ink);stroke-linecap:round;stroke-linejoin:round"';

  function virus() {
    var s = "";
    for (var i = 0; i < 8; i++) {
      var a = i * Math.PI / 4, c = Math.cos(a), n = Math.sin(a);
      s += '<path d="M' + (20 + 9 * c).toFixed(2) + " " + (20 + 9 * n).toFixed(2) + " L" + (20 + 14.5 * c).toFixed(2) + " " + (20 + 14.5 * n).toFixed(2) + '" ' + K + ' stroke-width="2.2"/>';
      s += '<circle cx="' + (20 + 15.5 * c).toFixed(2) + '" cy="' + (20 + 15.5 * n).toFixed(2) + '" r="2.3" ' + D + "/>";
    }
    return s + '<circle cx="20" cy="20" r="10.5" ' + D + "/>" +
      '<circle cx="20" cy="20" r="7" ' + L + ' stroke-width="0.8"/>' +
      '<circle cx="17" cy="17.5" r="1.6" ' + LF + '/><circle cx="23.5" cy="19" r="1.3" ' + LF + '/><circle cx="19" cy="23.5" r="1.4" ' + LF + "/>";
  }

  var ICONS = {
    virus: virus(),
    tank:
      '<path d="M8 23 L11 17.5 L31 17.5 L34 23 Z" ' + D + "/>" +
      '<path d="M14 17.5 Q14.5 11.5 20.5 11.5 L24 11.5 Q28 11.5 28 17.5 Z" ' + D + "/>" +
      '<rect x="27" y="12.8" width="11.5" height="2.6" rx="0.8" ' + D + "/>" +
      '<rect x="4" y="23.5" width="32" height="10" rx="5" ' + D + "/>" +
      '<path d="M11 20.3 H31" ' + L + ' stroke-width="0.9"/>' +
      '<circle cx="9.5" cy="28.5" r="2.3" ' + L + ' stroke-width="1"/><circle cx="16.5" cy="28.5" r="2.3" ' + L + ' stroke-width="1"/>' +
      '<circle cx="23.5" cy="28.5" r="2.3" ' + L + ' stroke-width="1"/><circle cx="30.5" cy="28.5" r="2.3" ' + L + ' stroke-width="1"/>' +
      '<circle cx="21" cy="14.5" r="1.2" ' + LF + "/>",
    pipeline:
      '<path d="M2 36 Q8 34 14 36 T26 36 T38 36" ' + MS + ' stroke-width="1.2"/>' +
      '<path d="M2 21 H15 L16.5 23 L15 25 L16.5 27 L15 29 H2 Z" ' + D + "/>" +
      '<rect x="10.5" y="18.5" width="3.2" height="13" rx="0.8" ' + D + "/>" +
      '<path d="M38 21 H25.5 L24 23 L25.5 25 L24 27 L25.5 29 H38 Z" ' + D + "/>" +
      '<rect x="26.5" y="18.5" width="3.2" height="13" rx="0.8" ' + D + "/>" +
      '<path d="M3.5 23.5 H9 M31 23.5 H36.5" ' + L + ' stroke-width="0.9"/>' +
      '<circle cx="20.5" cy="15" r="2.4" ' + M + '/><circle cx="17.5" cy="9.5" r="1.7" ' + M + '/><circle cx="21.5" cy="5" r="1.2" ' + M + "/>",
    pipe:
      '<rect x="2" y="17" width="36" height="9" rx="1" ' + D + "/>" +
      '<rect x="11" y="14.5" width="3.4" height="14" rx="0.8" ' + D + '/><rect x="25.6" y="14.5" width="3.4" height="14" rx="0.8" ' + D + "/>" +
      '<path d="M3.5 19.8 H9.5 M16.5 19.8 H23.5 M31 19.8 H36.5" ' + L + ' stroke-width="0.9"/>' +
      '<path d="M8 26 V33 M32 26 V33 M5 33.5 H11 M29 33.5 H35" ' + K + ' stroke-width="1.6"/>',
    valve:
      '<rect x="2" y="25" width="36" height="7" rx="1" ' + D + "/>" +
      '<rect x="14.5" y="20.5" width="11" height="15" rx="1.5" ' + D + "/>" +
      '<rect x="18.9" y="13" width="2.2" height="8" ' + D + "/>" +
      '<circle cx="20" cy="10" r="6.5" ' + K + ' stroke-width="2.4"/>' +
      '<path d="M13.5 10 H26.5 M20 3.5 V16.5" ' + K + ' stroke-width="1.4"/>' +
      '<path d="M17 28.5 H23 M4 27.5 H11 M29 27.5 H36" ' + L + ' stroke-width="1"/>',
    tanker:
      '<path d="M2 37 Q5 35.3 8 37 T14 37 T20 37 T26 37 T32 37 T38 37" ' + MS + ' stroke-width="1.2"/>' +
      '<path d="M2.5 26 H37.5 L33.5 33.5 H6.5 Z" ' + D + "/>" +
      '<path d="M6 26 A5 5 0 0 1 16 26 Z M15.5 26 A5 5 0 0 1 25.5 26 Z" ' + D + "/>" +
      '<rect x="28" y="17.5" width="6" height="8.5" rx="0.8" ' + D + '/><rect x="30" y="14" width="2" height="4" ' + D + "/>" +
      '<path d="M7.5 25.6 A3.6 3.6 0 0 1 14.5 25.6 M17 25.6 A3.6 3.6 0 0 1 24 25.6 M6.5 29.5 H33.5" ' + L + ' stroke-width="0.9"/>' +
      '<rect x="29.5" y="19.5" width="3" height="2" ' + LF + "/>",
    flame:
      '<path d="M20 3.5 C26.5 11 31.5 16.5 31.5 25 A11.5 11.5 0 0 1 8.5 25 C8.5 19 12.5 15 14.8 9.8 C16.8 14.6 18.6 15.8 19.8 17 C21.2 12.2 20.6 8 20 3.5 Z" ' + D + "/>" +
      '<path d="M20 34 A5.2 5.2 0 0 1 14.8 28.8 C14.8 25 17.8 23 20 19.5 C22.2 23 25.2 25 25.2 28.8 A5.2 5.2 0 0 1 20 34 Z" ' + L + ' stroke-width="1"/>',
    bulb:
      '<circle cx="20" cy="15.5" r="10.5" ' + D + "/>" +
      '<path d="M14.5 22 H25.5 V28.5 H14.5 Z" ' + D + "/>" +
      '<rect x="14.5" y="28" width="11" height="6" rx="1.5" ' + D + '/><path d="M17 34 H23 L21.5 37 H18.5 Z" ' + D + "/>" +
      '<path d="M15.5 16.5 L17.8 12 L20 16.5 L22.2 12 L24.5 16.5 M17.5 16.5 V22.5 M22.5 16.5 V22.5 M15 30.5 H25 M15 32.6 H25" ' + L + ' stroke-width="1"/>',
    pump:
      '<rect x="7" y="7" width="17" height="27.5" rx="2" ' + D + "/>" +
      '<rect x="10" y="10.5" width="11" height="7" rx="1" ' + LF + "/>" +
      '<path d="M24 14 H28.5 Q31.5 14 31.5 17 V28 Q31.5 31 34 31" ' + K + ' stroke-width="2"/>' +
      '<rect x="27.5" y="7.5" width="7" height="4" rx="1" ' + D + '/><rect x="5" y="34" width="21" height="3" rx="1" ' + D + "/>" +
      '<path d="M10.5 22 H20.5 M10.5 25 H20.5" ' + L + ' stroke-width="1"/>',
    radiator:
      '<rect x="4.5" y="9" width="5" height="24" rx="2.2" ' + D + '/><rect x="11" y="9" width="5" height="24" rx="2.2" ' + D + "/>" +
      '<rect x="17.5" y="9" width="5" height="24" rx="2.2" ' + D + '/><rect x="24" y="9" width="5" height="24" rx="2.2" ' + D + "/>" +
      '<rect x="30.5" y="9" width="5" height="24" rx="2.2" ' + D + "/>" +
      '<rect x="2.5" y="12" width="35" height="2.6" ' + D + '/><rect x="2.5" y="28" width="35" height="2.6" ' + D + "/>" +
      '<path d="M7 17 V25 M13.5 17 V25 M20 17 V25 M26.5 17 V25 M33 17 V25" ' + L + ' stroke-width="0.9"/>' +
      '<path d="M8 33 V37 M32 33 V37" ' + K + ' stroke-width="2"/>'
  };

  function inject() {
    if (document.getElementById("radar-icone")) return;
    var div = document.createElement("div");
    div.innerHTML = '<svg id="radar-icone" xmlns="http://www.w3.org/2000/svg" width="0" height="0" style="position:absolute" aria-hidden="true" focusable="false"><defs>' +
      Object.keys(ICONS).map(function (k) { return '<symbol id="ic-' + k + '" viewBox="0 0 40 40">' + ICONS[k] + "</symbol>"; }).join("") +
      "</defs></svg>";
    document.body.insertBefore(div.firstChild, document.body.firstChild);
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", inject); else inject();

  /** html di un'icona inline: Radar.iconHTML("flame", 20) */
  function iconHTML(name, size) {
    size = size || 20;
    return '<svg class="r-ic" width="' + size + '" height="' + size + '" viewBox="0 0 40 40" aria-hidden="true"><use href="#ic-' + name + '"/></svg>';
  }
  /** aggiunge un'icona a una selezione d3 SVG */
  function icon(sel, name, x, y, size) {
    return sel.append("use").attr("href", "#ic-" + name).attr("x", x).attr("y", y).attr("width", size).attr("height", size);
  }
  window.Radar = window.Radar || {};
  window.Radar.iconHTML = iconHTML;
  window.Radar.icon = icon;
  window.Radar.iconNames = Object.keys(ICONS);
})();
