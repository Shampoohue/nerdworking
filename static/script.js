function clicklike(button, user, post) {
    if (button.value == 1){
        if (button.classList.contains('clicked')){
            button.classList.remove('clicked');
        }
        fetch("/api/unlike/"+user+"/"+post)
        .then(response => response.json())  
        .then(json => {console.log(json)})
        .catch(console.log);
    } else{
        button.classList.add('clicked');
        fetch("/api/like/"+user+"/"+post)
        .then(response => response.json())  
        .then(json => {console.log(json)})
        .catch(console.log);
    }
}

function accept(id) {
    fetch("/api/accept/"+id)
    .then(response => response.json())  
    .then(json => {
        console.log(json)
        window.location.reload();
    })
    .catch(console.log);
}

function disableScroll() {
    scrollTop =
        window.pageYOffset ||
        document.documentElement.scrollTop;
    scrollLeft =
        window.pageXOffset ||
        document.documentElement.scrollLeft,
    window.onscroll = function () {
        window.scrollTo(scrollLeft, scrollTop);
    };
}

function enableScroll() {
    window.onscroll = function () { };
}