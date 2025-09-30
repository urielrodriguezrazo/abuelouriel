// script.js - minimal: mostrar secciones y manejar likes/dislikes
document.addEventListener('DOMContentLoaded', ()=> {
    const btnJuegos = document.getElementById('btn-juegos');
    const btnMis = document.getElementById('btn-mispublicaciones');
    const secJuegos = document.getElementById('seccion-juegos');
    const secMis = document.getElementById('seccion-mispublicaciones');
    const muro = document.getElementById('muro');

    btnJuegos.addEventListener('click', () => {
        secJuegos.classList.remove('oculto');
        secMis.classList.add('oculto');
    });

    btnMis.addEventListener('click', () => {
        secMis.classList.remove('oculto');
        secJuegos.classList.add('oculto');
        cargarPublicaciones();
    });

    // Al abrir por defecto, mostrar Mis Publicaciones
    secJuegos.classList.add('oculto');
    secMis.classList.remove('oculto');
    cargarPublicaciones();

    // Cargar publicaciones desde servidor
    async function cargarPublicaciones(){
        const resp = await fetch('/publicaciones');
        if(!resp.ok) return;
        const pubs = await resp.json();
        muro.innerHTML = '';
        pubs.forEach((p,index) => {
            const div = document.createElement('div');
            div.className = 'publicacion';
            let media = '';
            if(p.tipo === 'imagen' && p.archivo) media = `<img src="/${p.archivo}" alt="imagen">`;
            else if(p.tipo === 'video' && p.archivo) media = `<video controls><source src="/${p.archivo}"></video>`;
            div.innerHTML = `
                <div class="usuario">${p.usuario}</div>
                <div class="texto">${p.texto || ''}</div>
                ${media}
                <div class="interacciones">
                    <button data-idx="${index}" data-accion="like">👍 ${p.likes || 0}</button>
                    <button data-idx="${index}" data-accion="dislike">👎 ${p.dislikes || 0}</button>
                </div>
            `;
            muro.appendChild(div);
        });

        // asignar handlers a botones de interact
        muro.querySelectorAll('.interacciones button').forEach(btn => {
            btn.addEventListener('click', async (e) => {
                const idx = btn.getAttribute('data-idx');
                const accion = btn.getAttribute('data-accion');
                await fetch(`/interact/${idx}`, {
                    method:'POST',
                    headers:{'Content-Type':'application/x-www-form-urlencoded'},
                    body:`accion=${accion}`
                });
                cargarPublicaciones();
            });
        });
    }
});