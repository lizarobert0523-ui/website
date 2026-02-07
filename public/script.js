document.addEventListener('DOMContentLoaded', () => {
  const form = document.getElementById('regForm');
  const msg = document.getElementById('message');

  form.addEventListener('submit', async (e) => {
    e.preventDefault();
    msg.textContent = '';
    msg.className = 'message';

    const data = {
      surname: form.surname.value.trim(),
      name: form.name.value.trim(),
      phone: form.phone.value.trim(),
      email: form.email.value.trim(),
    };

    // client-side email validation (simple)
    const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    if (!emailRegex.test(data.email)) {
      msg.textContent = 'Имэйл формат буруу. Жишээ: example@domain.com';
      msg.classList.add('error');
      return;
    }

    try {
      const res = await fetch('/api/register', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(data),
      });
      const json = await res.json();
      if (json.ok) {
        msg.textContent = json.message || 'Бүртгэл амжилттай.';
        msg.classList.add('success');
        form.reset();
      } else {
        msg.textContent = json.message || 'Алдаа гарлаа.';
        msg.classList.add('error');
      }
    } catch (err) {
      msg.textContent = 'Сервертэй холбогдож чадсангүй.';
      msg.classList.add('error');
    }
  });
});
