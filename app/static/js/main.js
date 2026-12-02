

function changeSection(target) {
    $('section').each(function() {
        if (this.id != target) {
            this.classList.add('inactive')
        } else {
            this.classList.remove('inactive')
        }
    })
}


$(function() {
    const navbar = document.getElementById('navbar')
    const observer = new IntersectionObserver( 
        ([e]) => e.target.classList.toggle("pinned", e.intersectionRatio < 1),
        { threshold: [1] }
    );
    observer.observe(navbar);
    document.getElementById('footer-year').textContent = (new Date()).getFullYear()

    $('#content').on('fragmentloaded',function() {
        // document.querySelector("html, body").scrollTop =     
        $("html, body").animate(
                { scrollTop:document.getElementById('content').offsetTop - document.getElementById('navbar').getBoundingClientRect().height - 10},
                200,
                "swing",
            );
    })
})


