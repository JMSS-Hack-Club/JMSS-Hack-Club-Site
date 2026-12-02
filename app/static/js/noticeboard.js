$(async function() {

    const response = await fetch('/api/notices',
        {
            method: 'GET'
        }

    )

    if (!response.ok) {
        throw new Error(`${response.status} : ${response.statusText}`)
    }
    const data = response.json()

    const $board = $('#board')


    for (const notice of data['notices']) {
        
        const n = document.createElement('div')
        n.classList.add('notice')

        n.innerHTML = `
            <header>${notice['title']}</header>
            <div class="text">${marked.parse(notice['content'])}</div
        `

        $board.appendChild(n)
    }

})