"use strict";
(function(root){
const examples={
  phishing:{url:"https://example.com/"},
  maintenance:{type:"L",air_temperature:300,process_temperature:310,rotational_speed:1500,torque:40,tool_wear:100},
  shoppers:{administrative:2,administrative_duration:30,informational:0,informational_duration:0,productrelated:15,productrelated_duration:450,bouncerates:.02,exitrates:.04,specialday:0,month:"May",operatingsystems:"2",browser:"2",region:"1",traffictype:"2",visitortype:"Returning_Visitor",weekend:"False"},
  credit:{x1:50000,x6:0,x7:0,x8:0,x9:0,x10:0,x11:0,x12:10000,x13:9500,x14:9000,x15:8500,x16:8000,x17:7500,x18:1000,x19:1000,x20:1000,x21:1000,x22:1000,x23:1000}
};

function loadExample(inputs,model){
  const values=examples[model]||{};
  for(const input of inputs) input.value=values[input.name]??"";
}

function reset(inputs){
  for(const input of inputs) input.value="";
}

const controls={examples,loadExample,reset};
if(typeof module!=="undefined"&&module.exports) module.exports=controls;
else root.DataForgeFormControls=controls;
})(typeof window==="undefined"?globalThis:window);
