import { mount } from '@vue/test-utils';
import App from '../../src/App.vue';

describe('App.vue', () => {
  it('renders greeting', () => {
    const wrapper = mount(App);
    expect(wrapper.get('[data-testid="greeting"]').text()).toContain('Hello');
  });
});
