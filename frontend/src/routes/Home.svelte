<script>
  let gear_list = []

  function get_gear_list() {
    fetch("http://127.0.0.1:8000/api/gear/list").then((response) => {
      response.json().then((json) => {
        console.log("Response JSON:", json) // 실제 데이터를 출력
        gear_list = json
      })
    })
  }
  get_gear_list()
</script>

<ul>
  {#each gear_list as gear}
    <h1>{gear.company}</h1>
    <li>{gear.content}</li>
  {/each}
</ul>