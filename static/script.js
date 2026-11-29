function clicklike(button, post, main=false) {
    if (button.value == 1){
        if (button.classList.contains('clicked')){
            button.classList.remove('clicked');
        }
        fetch("/api/unlike/"+post)
        .then(response => response.json())  
        .then(json => {
            console.log(json);
            if (main){
                window.location.reload();
            }
        })
        .catch(console.log);
    } else{
        button.classList.add('clicked');
        fetch("/api/like/"+post)
        .then(response => response.json())  
        .then(json => {
            console.log(json);
            if (main){
                window.location.reload();
            }
        })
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

function friendRequest(button, otherid, youraccept, otheraccept, associates=false){
    var url = "/api/socio/";
    var procedure = "";
    if(youraccept === 1 && otheraccept === 1){
        return;
    } else if(youraccept === 1 && otheraccept === 0){
        procedure = "rescind";
    } else if(youraccept === 0 && otheraccept === 1){
        procedure = "accept";
    } else if(youraccept === 0 && otheraccept === 0){
        procedure = "request";
    } else {
        return;
    }
    url += procedure+"/"+otherid;
    fetch(url)
    .then(response => response.json())
    .then(json => {
        console.log(json);
        button.innerHTML = json.button;
        button.onclick = function() {friendRequest(button, otherid, json.iaccept, json.youaccept);}
        if (associates){
            window.location.reload();
        }
    })
    .catch(console.log);
}

function deleteSocios(id){
    fetch("/api/socio/rescind/"+id)
    .then(response => response.json())
    .then(json => {
        console.log(json);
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