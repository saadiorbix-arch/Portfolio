document.addEventListener('click',function(e){var b=e.target.closest('.nav-burger');if(b){document.querySelector('.nav-links').classList.toggle('open');return}var d=e.target.closest('.nav-dd>button');if(d)d.parentNode.classList.toggle('open')});
function handleFormSubmit(e){e.preventDefault();var s=document.getElementById('formOk');if(s)s.classList.add('active');e.target.reset()}
