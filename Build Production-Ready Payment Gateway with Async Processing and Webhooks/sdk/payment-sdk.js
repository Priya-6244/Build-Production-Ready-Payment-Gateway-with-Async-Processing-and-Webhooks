
window.PaymentSDK = {
  init: function(config){
    console.log("SDK initialized", config);
  },
  createPayment: async function(data){
    return fetch("http://localhost:8000/payments",{
      method:"POST",
      headers:{"Content-Type":"application/json"},
      body:JSON.stringify(data)
    })
  }
}
