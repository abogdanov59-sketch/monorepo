/** @type {import('jest').Config} */
module.exports = {
  preset: 'ts-jest',
  testEnvironment: 'jsdom',
  moduleFileExtensions: ['ts', 'tsx', 'js', 'json', 'vue'],
  transform: {
    '^.+\\.(ts|tsx)$': 'ts-jest',
    '^.+\\.vue$': 'vue-jest'
  },
  collectCoverageFrom: ['src/**/*.{ts,vue}'],
  reporters: ['default', ['jest-junit', { outputName: 'junit.xml' }]]
};
