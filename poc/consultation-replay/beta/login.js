const form = document.getElementById('beta-login');
const status = document.getElementById('beta-login-status');

form.addEventListener('submit', async (event) => {
  event.preventDefault();
  const submit = form.querySelector('button[type="submit"]');
  const credentials = Object.fromEntries(new FormData(form));
  submit.disabled = true;
  status.textContent = 'A iniciar sessão…';
  try {
    const response = await fetch(form.action, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(credentials),
    });
    const result = await response.json();
    if (!response.ok) {
      status.textContent = result.error;
      return;
    }
    form.reset();
    location.replace('/consulta');
  } catch {
    status.textContent = 'Não foi possível ligar ao servidor local. Tente novamente.';
  } finally {
    submit.disabled = false;
  }
});
