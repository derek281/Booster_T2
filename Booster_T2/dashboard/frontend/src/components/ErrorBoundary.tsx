import { Component, type ErrorInfo, type ReactNode } from "react";

interface Props {
  scope: string;
  children: ReactNode;
}

interface State {
  error: Error | null;
}

/** Contains a render failure to one panel/page instead of blanking the app. */
export class ErrorBoundary extends Component<Props, State> {
  state: State = { error: null };

  static getDerivedStateFromError(error: Error): State {
    return { error };
  }

  componentDidCatch(error: Error, info: ErrorInfo): void {
    console.error(`[${this.props.scope}] render error`, error, info.componentStack);
  }

  render() {
    if (this.state.error) {
      return (
        <div className="render-error tone-error" role="alert">
          <strong>{this.props.scope} failed to render.</strong>
          <span className="mono">{this.state.error.message}</span>
          <button type="button" className="btn btn--sm" onClick={() => this.setState({ error: null })}>
            Retry
          </button>
        </div>
      );
    }
    return this.props.children;
  }
}
