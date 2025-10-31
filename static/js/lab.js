document.addEventListener('DOMContentLoaded', function() {
    // Tab switching functionality
    const tabBtns = document.querySelectorAll('.tab-btn');
    const tabContents = document.querySelectorAll('.tab-content');

    tabBtns.forEach(btn => {
        btn.addEventListener('click', () => {
            const tabName = btn.dataset.tab;
            
            tabBtns.forEach(b => b.classList.remove('active'));
            tabContents.forEach(c => c.classList.remove('active'));
            
            btn.classList.add('active');
            document.getElementById(tabName).classList.add('active');
        });
    });

    // Check proxy status
    checkProxyStatus();
});

async function checkProxyStatus() {
    try {
        const response = await fetch('/api/proxy/status');
        const data = await response.json();
        
        const statusIndicator = document.querySelector('.status-indicator');
        statusIndicator.className = 'status-indicator ' + (data.active ? 'active' : 'inactive');
        statusIndicator.textContent = data.active ? 'Connected' : 'Disconnected';
    } catch (error) {
        console.error('Failed to check proxy status:', error);
    }
}

async function submitFlag(event) {
    event.preventDefault();
    const form = event.target;
    const flag = form.flag.value;

    try {
        const response = await fetch('/api/submit-flag', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ flag })
        });

        const result = await response.json();
        
        if (result.correct) {
            showSuccess('Congratulations! Flag is correct!');
        } else {
            showError('Incorrect flag. Try again!');
        }
    } catch (error) {
        showError('Error submitting flag');
    }
}

function resetLab() {
    if (confirm('Are you sure you want to reset the lab? All progress will be lost.')) {
        fetch('/api/reset-lab', { method: 'POST' })
            .then(response => response.json())
            .then(data => {
                if (data.success) {
                    window.location.reload();
                }
            });
    }
}

function showHint() {
    fetch('/api/get-hint')
        .then(response => response.json())
        .then(data => {
            alert(data.hint);
        });
}

// Add terminal functionality
const terminal = {
    history: [],
    currentIndex: 0,
    
    init() {
        const terminalInput = document.createElement('input');
        terminalInput.type = 'text';
        terminalInput.className = 'terminal-input';
        
        terminalInput.addEventListener('keydown', (e) => {
            if (e.key === 'Enter') {
                this.executeCommand(e.target.value);
                e.target.value = '';
            } else if (e.key === 'ArrowUp') {
                this.navigateHistory('up');
            } else if (e.key === 'ArrowDown') {
                this.navigateHistory('down');
            }
        });

        document.querySelector('.terminal-body').appendChild(terminalInput);
    },

    async executeCommand(command) {
        this.history.push(command);
        this.currentIndex = this.history.length;

        const output = document.createElement('div');
        output.className = 'terminal-line';
        output.innerHTML = `<span class="prompt">$</span> ${command}`;

        try {
            const response = await fetch('/api/terminal/execute', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ command })
            });
            
            const result = await response.json();
            if (result.output) {
                output.innerHTML += `<br>${result.output}`;
            }
        } catch (error) {
            output.innerHTML += '<br>Command execution failed';
        }

        document.querySelector('.terminal-body').appendChild(output);
    },

    navigateHistory(direction) {
        if (direction === 'up' && this.currentIndex > 0) {
            this.currentIndex--;
        } else if (direction === 'down' && this.currentIndex < this.history.length) {
            this.currentIndex++;
        }

        const input = document.querySelector('.terminal-input');
        input.value = this.history[this.currentIndex] || '';
    }
};

// Initialize terminal when terminal tab is active
document.querySelector('[data-tab="terminal"]').addEventListener('click', () => {
    if (!terminal.initialized) {
        terminal.init();
        terminal.initialized = true;
    }
});

// Add auto-save for notes
let notesSaveTimeout;
document.getElementById('labNotes').addEventListener('input', (e) => {
    clearTimeout(notesSaveTimeout);
    notesSaveTimeout = setTimeout(() => {
        saveNotes(e.target.value);
    }, 1000);
});

async function saveNotes(content) {
    try {
        await fetch('/api/notes/save', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ content })
        });
    } catch (error) {
        console.error('Failed to save notes:', error);
    }
}

// Add notifications system
function showNotification(message, type = 'info') {
    const notification = document.createElement('div');
    notification.className = `notification ${type}`;
    notification.textContent = message;
    
    document.body.appendChild(notification);
    setTimeout(() => notification.remove(), 3000);
}

// Override existing success/error functions
function showSuccess(message) {
    showNotification(message, 'success');
}

function showError(message) {
    showNotification(message, 'error');
}