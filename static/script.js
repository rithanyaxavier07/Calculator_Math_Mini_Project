function showTab(id) {
    document.querySelectorAll('.tab-content').forEach(tab => tab.style.display = 'none');
    document.getElementById(id).style.display = 'block';
}

function calculateNewton() {
    fetch('/newton', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({
            function: nr_function.value,
            guess: nr_guess.value,
            tolerance: nr_tol.value,
            iterations: nr_iter.value
        })
    }).then(res => res.json()).then(data => {
        nr_output.innerHTML = data.error ? data.error :
            "Result: " + data.result + "<br>" + data.steps.join("<br>");
    });
}

function calculateSimpson() {
    fetch('/simpson', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({
            function: sim_function.value,
            a: sim_a.value,
            b: sim_b.value,
            n: sim_n.value
        })
    }).then(res => res.json()).then(data => {
        sim_output.innerHTML = data.error ? data.error :
            "Result: " + data.result;
    });
}

function calculateTaylor() {
    fetch('/taylor', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({
            function: t_function.value,
            x: t_x.value,
            y: t_y.value,
            h: t_h.value,
            steps: t_steps.value
        })
    }).then(res => res.json()).then(data => {
        t_output.innerHTML = data.error ? data.error :
            "Final Result: " + data.result + "<br>" + data.steps.join("<br>");
    });
}