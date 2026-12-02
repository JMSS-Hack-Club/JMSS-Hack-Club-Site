async function buildBoard() {
    const response = await fetch('/api/notices',
        {
            method: 'GET'
        }

    )

    if (!response.ok) {
        throw new Error(`${response.status} : ${response.statusText}`)
    }
    const data = await response.json()

    console.log(data)

    const board = document.getElementById('board')
    board.innerHTML = ''

    for (const notice of data['notices']) {
        
        const n = document.createElement('div')
        n.classList.add('notice')

        n.innerHTML = `
            <header>${notice['title']}</header>
            <div class="date">${notice['date']}<div>
            <div class="text">${marked.parse(notice['content'])}</div
        `

        board.appendChild(n)
    }
}

$(async function() {
    buildBoard()


})