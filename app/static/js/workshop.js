async function buildToolbox() {
    const search = document.getElementById('search-box')

    const query = new URLSearchParams({
        search_query: search.value
    });
    const response = await fetch(`/api/workshop/equipment?${query.toString()}`,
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

        if (!equipment['available']) {
            ec.classList.add('unavailable')
        }

        const coverImage = document.createElement('div')
        coverImage.classList.add('cover-image')
        coverImage.style.backgroundImage = `url(${equipment['cover_image']})`
        ec.append(coverImage)

        const textBody = document.createElement('div')
        ec.append(textBody)

        const tagListContainer = document.createElement('div')
        tagListContainer.classList.add('taglist')

        const tagList = document.createElement('ul')
        tagListContainer.append(tagList)

        for (tag in equipment['tags']) {
            const tag = document.createElement('li')
            tag.textContent = tag
            tagList.append(tag)
        }

        const eName = document.createElement('header')
        eName.textContent = equipment['name']

        const costText = document.createElement('div')
        costText.classList.add('cost')
        costText.textContent = `Cost: ${equipment['cost']}`

        textBody.append(tagListContainer, eName, costText)

        // ec.style.setProperty('--cover-image',equipment['cover_image'])

        ec.onclick = () => {

        }

        toolbox.appendChild(ec)
    }
}

$(()=>{
    console.log('Workshop loaded')
    document.getElementById('search-box').value = ''
    const placeholders = [
        'Thingimabob', 
        'hot stick',
        'what was it called again...',
        'USB',
        'Filter by name...',
        '4D printer',
        'Screwdriver',
        'Sledgehammer',
        'welding torch'
    ]

    document.getElementById('search-box').placeholder = placeholders[Math.round(placeholders.length * Math.random())]
    document.getElementById('search-btn').onclick = buildToolbox
    buildToolbox()
})