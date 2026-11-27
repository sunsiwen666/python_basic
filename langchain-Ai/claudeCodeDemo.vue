<template>
  <div class="calculator-container">
    <div class="calculator">
      <!-- Display Area -->
      <div class="display">
        <div class="expression">{{ expression || '0' }}</div>
        <div class="result" v-if="currentResult !== null">{{ currentResult }}</div>
      </div>

      <!-- Calculator Buttons -->
      <div class="keypad">
        <button @click="clearAll" class="btn btn-clear">C</button>
        <button @click="clearEntry" class="btn btn-clear-entry">CE</button>
        <button @click="toggleSign" class="btn btn-operator">±</button>
        <button @click="setOperator('/')" class="btn btn-operator">÷</button>

        <button @click="appendNumber('7')" class="btn btn-number">7</button>
        <button @click="appendNumber('8')" class="btn btn-number">8</button>
        <button @click="appendNumber('9')" class="btn btn-number">9</button>
        <button @click="setOperator('*')" class="btn btn-operator">×</button>

        <button @click="appendNumber('4')" class="btn btn-number">4</button>
        <button @click="appendNumber('5')" class="btn btn-number">5</button>
        <button @click="appendNumber('6')" class="btn btn-number">6</button>
        <button @click="setOperator('-')" class="btn btn-operator">−</button>

        <button @click="appendNumber('1')" class="btn btn-number">1</button>
        <button @click="appendNumber('2')" class="btn btn-number">2</button>
        <button @click="appendNumber('3')" class="btn btn-number">3</button>
        <button @click="setOperator('+')" class="btn btn-operator">+</button>

        <button @click="appendNumber('0')" class="btn btn-number btn-zero">0</button>
        <button @click="appendDecimal" class="btn btn-number">.</button>
        <button @click="calculate" class="btn btn-equals">=</button>
      </div>
    </div>

    <!-- Calculation History -->
    <div class="history">
      <h3>Calculation History</h3>
      <div v-if="history.length === 0" class="history-empty">
        No calculations yet
      </div>
      <ul v-else class="history-list">
        <li v-for="(entry, index) in history" :key="index" class="history-entry">
          <span class="history-expression">{{ entry.expression }}</span>
          <span class="history-result">= {{ entry.result }}</span>
        </li>
      </ul>
    </div>

    <!-- API Status -->
    <div v-if="apiError" class="api-error">
      ⚠️ {{ apiError }}
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed } from 'vue';
import { sendCalculationToBackend, type CalculationEntry } from './api/calculatorApi';

// TypeScript Interfaces
interface CalculatorState {
  currentValue: string;
  previousValue: string | null;
  operator: string | null;
  waitingForOperand: boolean;
}

// Reactive State
const state = ref<CalculatorState>({
  currentValue: '0',
  previousValue: null,
  operator: null,
  waitingForOperand: false
});

const history = ref<CalculationEntry[]>([]);
const apiError = ref<string | null>(null);

// Computed Properties
const expression = computed(() => {
  if (state.value.previousValue && state.value.operator) {
    const op = state.value.operator;
    const displayOp = op === '*' ? '×' : op === '/' ? '÷' : op === '-' ? '−' : op;
    return `${state.value.previousValue} ${displayOp} ${state.value.currentValue}`;
  }
  return state.value.currentValue;
});

const currentResult = computed(() => {
  if (state.value.previousValue && state.value.operator && !state.value.waitingForOperand) {
    return calculateResult(
      parseFloat(state.value.previousValue),
      parseFloat(state.value.currentValue),
      state.value.operator
    );
  }
  return null;
});

// Calculator Functions
function appendNumber(num: string): void {
  if (state.value.waitingForOperand) {
    state.value.currentValue = num;
    state.value.waitingForOperand = false;
  } else {
    state.value.currentValue = state.value.currentValue === '0' ? num : state.value.currentValue + num;
  }
}

function appendDecimal(): void {
  if (state.value.waitingForOperand) {
    state.value.currentValue = '0.';
    state.value.waitingForOperand = false;
  } else if (!state.value.currentValue.includes('.')) {
    state.value.currentValue += '.';
  }
}

function setOperator(op: string): void {
  const current = parseFloat(state.value.currentValue);

  if (state.value.previousValue === null) {
    state.value.previousValue = state.value.currentValue;
  } else if (state.value.operator && !state.value.waitingForOperand) {
    const result = calculateResult(
      parseFloat(state.value.previousValue),
      current,
      state.value.operator
    );
    state.value.currentValue = String(result);
    state.value.previousValue = String(result);
  }

  state.value.operator = op;
  state.value.waitingForOperand = true;
}

function calculateResult(prev: number, current: number, op: string): number {
  switch (op) {
    case '+': return prev + current;
    case '-': return prev - current;
    case '*': return prev * current;
    case '/': return current !== 0 ? prev / current : NaN;
    default: return current;
  }
}

async function calculate(): Promise<void> {
  if (!state.value.operator || state.value.previousValue === null) {
    return;
  }

  const prev = parseFloat(state.value.previousValue);
  const current = parseFloat(state.value.currentValue);
  const result = calculateResult(prev, current, state.value.operator);

  if (isNaN(result) || !isFinite(result)) {
    apiError.value = 'Invalid calculation (division by zero or NaN)';
    return;
  }

  const expressionStr = `${state.value.previousValue} ${getOperatorSymbol(state.value.operator)} ${state.value.currentValue}`;
  const roundedResult = Math.round(result * 1000000000) / 1000000000; // Handle floating point precision

  // Add to history
  const historyEntry: CalculationEntry = {
    expression: expressionStr,
    result: roundedResult,
    timestamp: new Date().toISOString()
  };

  history.value.unshift(historyEntry);

  // Send to backend
  try {
    apiError.value = null;
    await sendCalculationToBackend(historyEntry);
  } catch (error) {
    console.error('Failed to send calculation to backend:', error);
    apiError.value = 'Failed to sync with server';
  }

  // Reset state
  state.value.currentValue = String(roundedResult);
  state.value.previousValue = null;
  state.value.operator = null;
  state.value.waitingForOperand = true;
}

function getOperatorSymbol(op: string): string {
  const symbols: Record<string, string> = {
    '+': '+',
    '-': '−',
    '*': '×',
    '/': '÷'
  };
  return symbols[op] || op;
}

function clearAll(): void {
  state.value.currentValue = '0';
  state.value.previousValue = null;
  state.value.operator = null;
  state.value.waitingForOperand = false;
  apiError.value = null;
}

function clearEntry(): void {
  state.value.currentValue = '0';
  apiError.value = null;
}

function toggleSign(): void {
  const current = parseFloat(state.value.currentValue);
  state.value.currentValue = String(current * -1);
}
</script>

<style scoped>
.calculator-container {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 20px;
  padding: 20px;
  max-width: 100%;
  box-sizing: border-box;
}

.calculator {
  background: linear-gradient(145deg, #2d2d2d, #1a1a1a);
  border-radius: 20px;
  padding: 20px;
  box-shadow: 0 10px 40px rgba(0, 0, 0, 0.3);
  width: 100%;
  max-width: 320px;
}

.display {
  background: #1a1a1a;
  border-radius: 12px;
  padding: 20px;
  margin-bottom: 20px;
  min-height: 80px;
  display: flex;
  flex-direction: column;
  justify-content: flex-end;
  align-items: flex-end;
}

.expression {
  color: #888;
  font-size: 1rem;
  min-height: 1.5rem;
  word-break: break-all;
}

.result {
  color: #fff;
  font-size: 2rem;
  font-weight: 600;
  margin-top: 5px;
}

.keypad {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 10px;
}

.btn {
  border: none;
  border-radius: 12px;
  padding: 18px;
  font-size: 1.2rem;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.2s ease;
  min-height: 60px;
}

.btn:hover {
  transform: translateY(-2px);
  box-shadow: 0 5px 15px rgba(0, 0, 0, 0.2);
}

.btn:active {
  transform: translateY(0);
}

.btn-number {
  background: #3d3d3d;
  color: #fff;
}

.btn-number:hover {
  background: #4d4d4d;
}

.btn-operator {
  background: #ff9500;
  color: #fff;
}

.btn-operator:hover {
  background: #ffaa33;
}

.btn-equals {
  background: #34c759;
  color: #fff;
}

.btn-equals:hover {
  background: #4cd964;
}

.btn-clear, .btn-clear-entry {
  background: #ff3b30;
  color: #fff;
}

.btn-clear:hover, .btn-clear-entry:hover {
  background: #ff6259;
}

.btn-zero {
  grid-column: span 2;
}

.history {
  background: #f5f5f5;
  border-radius: 16px;
  padding: 20px;
  width: 100%;
  max-width: 400px;
  max-height: 300px;
  overflow-y: auto;
}

.history h3 {
  margin: 0 0 15px 0;
  color: #333;
  font-size: 1.1rem;
}

.history-empty {
  color: #999;
  text-align: center;
  padding: 20px;
}

.history-list {
  list-style: none;
  padding: 0;
  margin: 0;
}

.history-entry {
  display: flex;
  justify-content: space-between;
  padding: 10px;
  margin-bottom: 8px;
  background: #fff;
  border-radius: 8px;
  box-shadow: 0 2px 5px rgba(0, 0, 0, 0.05);
}

.history-expression {
  color: #666;
  font-size: 0.9rem;
}

.history-result {
  color: #333;
  font-weight: 600;
  font-size: 0.9rem;
}

.api-error {
  background: #fff3cd;
  border: 1px solid #ffc107;
  border-radius: 8px;
  padding: 10px 20px;
  color: #856404;
  font-size: 0.9rem;
}

/* Responsive Design */
@media (max-width: 480px) {
  .calculator-container {
    padding: 10px;
  }

  .calculator {
    padding: 15px;
    border-radius: 15px;
  }

  .btn {
    padding: 15px;
    font-size: 1.1rem;
    min-height: 50px;
  }

  .display {
    padding: 15px;
    min-height: 70px;
  }

  .result {
    font-size: 1.6rem;
  }

  .history {
    max-height: 200px;
    padding: 15px;
  }
}

@media (max-width: 360px) {
  .btn {
    padding: 12px;
    font-size: 1rem;
    min-height: 45px;
  }

  .keypad {
    gap: 8px;
  }
}
</style>