async function buildToolbox() {
    const response = await fetch('{{url_for("api.get_equipment")}}',
        {
            method: 'GET'
        }

    )

    if (!response.ok) {
        throw new Error(`${response.status} : ${response.statusText}`)
    }
    const data = await response.json()

    console.log(data)

    const toolbox = document.getElementById('toolbox-container')
    toolbox.innerHTML = ''

    for (const equipment of data['equipment']) {
        
        const ec = document.createElement('div')
        ec.classList.add('equipment-card')

        ec.innerHTML = `
            <header>${equipment['name']}</header>
            <div class="cost">${equipment['cost']}<div>
            <div class="description">${marked.parse(equipment['description'])}</div
        `

        toolbox.appendChild(ec)
    }
}

(async ()=>{
    buildToolbox()
})