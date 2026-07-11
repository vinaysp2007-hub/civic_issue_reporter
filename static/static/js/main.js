function getLocation(){

if(navigator.geolocation){

navigator.geolocation.getCurrentPosition(

function(position){

document.getElementById("location").value=

position.coords.latitude + "," +

position.coords.longitude;

},

function(){

alert("Unable to get location.");

}

);

}
else{

alert("Geolocation not supported.");

}

}