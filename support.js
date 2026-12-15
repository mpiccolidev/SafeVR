const $ = id => document.getElementById(id);
const email = 'vrlab.cys@gmail.com';
const english = document.documentElement.lang === 'en';
const messages = english ? {
  unknown: 'Not provided', heading: 'SafeVR | Support report', date: 'Date',
  type: 'Type', version: 'Version', device: 'Device', reply: 'Reply email',
  subject: 'Subject', description: 'Description', steps: 'Steps to reproduce',
  generated: 'Report prepared. It has not been sent yet.',
  copied: 'Report copied.', select: 'Select and copy the text manually.'
} : {
  unknown: 'No informado', heading: 'SafeVR | Reporte de soporte', date: 'Fecha',
  type: 'Tipo', version: 'Versión', device: 'Dispositivo', reply: 'Correo de respuesta',
  subject: 'Asunto', description: 'Descripción', steps: 'Pasos para reproducir',
  generated: 'Reporte generado. Todavía no fue enviado.',
  copied: 'Reporte copiado.', select: 'Seleccioná y copiá el texto manualmente.'
};
let report = '';
$('report').addEventListener('submit', e => {
  e.preventDefault();
  const v = id => $(id).value.trim() || messages.unknown;
  const type = english ? $('type').selectedOptions[0].textContent : v('type');
  const device = english ? $('device').selectedOptions[0].textContent : v('device');
  report = [
    messages.heading, messages.date + ': ' + new Date().toISOString(),
    messages.type + ': ' + type, messages.version + ': ' + v('version'),
    messages.device + ': ' + device, messages.reply + ': ' + v('email'),
    messages.subject + ': ' + v('subject'), '',
    messages.description + ':', v('description'), '',
    messages.steps + ':', v('steps')
  ].join('\n');
  $('output').value = report;
  $('send').href = 'mailto:' + email + '?subject=' +
    encodeURIComponent('SafeVR - ' + type + ' - ' + v('subject')) +
    '&body=' + encodeURIComponent(report);
  $('result').hidden = false;
  $('feedback').textContent = messages.generated;
  $('result').scrollIntoView({behavior: 'smooth', block: 'start'});
});
$('copy').addEventListener('click', async () => {
  try {
    await navigator.clipboard.writeText(report);
    $('feedback').textContent = messages.copied;
  } catch {
    $('output').focus();
    $('output').select();
    $('feedback').textContent = messages.select;
  }
});
$('save').addEventListener('click', () => {
  const url = URL.createObjectURL(new Blob([report], {type: 'text/plain;charset=utf-8'}));
  const a = document.createElement('a');
  a.href = url;
  a.download = english ? 'SafeVR-report.txt' : 'SafeVR-reporte.txt';
  a.click();
  setTimeout(() => URL.revokeObjectURL(url), 1000);
});
