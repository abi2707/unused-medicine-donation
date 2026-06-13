// CAPTCHA Generation
function generateCaptcha() {
    const captchaText = document.getElementById('captcha');
    const randomCode = Math.random().toString(36).substring(2, 8);
    captchaText.innerText = randomCode.toUpperCase();
}

function validateCaptcha() {
    const userCaptcha = document.getElementById('captchaInput').value.toUpperCase();
    const captchaText = document.getElementById('captcha').innerText;
    if (userCaptcha === captchaText) {
        alert('CAPTCHA validated successfully.');
    } else {
        alert('Incorrect CAPTCHA, please try again.');
    }
}

window.onload = generateCaptcha;
