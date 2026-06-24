console.log("🔥 INJECTED: Solo Leveling script is running!");

// Set up a timer to check the DOM every 500 milliseconds
let checkInterval = setInterval(() => {
    let x = document.getElementById("about")

    if (x) {
        console.log("x: ", x)
        clearInterval(checkInterval);
    }
    else{
        console.log("Still checking for the about")
    }

}, 500)