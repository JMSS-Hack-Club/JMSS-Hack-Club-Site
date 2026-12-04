async function buildToolbox() {
    const response = await fetch('/api/workshop/equipment',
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


        var taglist = ""
        for (tag in equipment['tags']) {
            taglist += `<li>${tag}</li>`
        }

        ec.innerHTML = `
        <div class="cover-image"></div>
        <div>
            <div class="taglist">
                <ul>
                <li>Equipment</li>
                ${taglist}
                </ul>
            </div>
            <div><header>${equipment['name']}</header></div>
            <div class="cost">Cost : ${equipment['cost']}<div>
            <div class="description">${marked.parse(equipment['description'])}</div
        </div>
            `

        ec.querySelector('.cover-image').style.backgroundImage = `url(${equipment['cover_image']})`
        // ec.style.setProperty('--cover-image',equipment['cover_image'])

        ec.onclick = () => {

        }

        toolbox.appendChild(ec)
    }
}

$(()=>{
    console.log('Workshop loaded')
    buildToolbox()
})