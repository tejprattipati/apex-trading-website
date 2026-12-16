(() => {
  const form = document.querySelector('#interest-form');
  if (!form) return;
  // Set after the Apps Script web app has been deployed and tested.
  const endpoint = 'https://script.google.com/macros/s/AKfycbx-BEkiwnfSJ2hJr_q_gdM0pFMSQsTWM5UEq20cu0FAG9STcoPEuouXIFW8-dntw-HS-w/exec';
  const status = form.querySelector('.interest-status');
  const button = form.querySelector('button[type="submit"]');
  const frame = document.querySelector('iframe[name="interest-result"]');
  let pending = '';
  let timer;
  form.addEventListener('submit', event => {
    if (!endpoint) { event.preventDefault(); status.textContent = 'This form is not available yet. Please try again later.'; return; }
    if (pending) { event.preventDefault(); return; }
    pending = crypto.randomUUID();
    form.action = endpoint;
    form.elements.origin.value = location.origin;
    form.elements.request_id.value = pending;
    button.disabled = true;
    status.textContent = 'Sending your information…';
    timer = setTimeout(() => { pending = ''; button.disabled = false; status.textContent = 'We could not confirm the submission. Please contact ATG before trying again.'; }, 25000);
  });
  window.addEventListener('message', event => {
    if (!pending || !/^https:\/\/(?:[a-z0-9-]+\.)*googleusercontent\.com$/i.test(event.origin)) return;
    const result = event.data;
    if (!result || result.type !== 'atg-interest-result' || result.id !== pending) return;
    clearTimeout(timer); pending = ''; button.disabled = false;
    if (result.status === 'ok') { form.reset(); status.textContent = 'You’re on the list! Check your Michigan email for a confirmation.'; }
    else if (result.status === 'saved_no_email') { form.reset(); status.textContent = 'You’re on the list, but we couldn’t send a confirmation email. Please contact ATG if you have questions.'; }
    else if (result.status === 'not_eligible') status.textContent = 'This interest list is not collecting sophomore responses at this time. Your information has not been added to the sheet.';
    else if (result.status === 'duplicate') status.textContent = 'We recently received a submission for this uniqname. Please check your email or contact ATG.';
    else status.textContent = 'We couldn’t submit your information. Please check your entries and try again.';
  });
})();
