const backendUrl = process.env.BACKEND_API_URL ?? "http://localhost:5199";

export interface BackendCallResult<T> {
  ok: boolean;
  status: number;
  data?: T;
  error?: string;
}

// Server-side only: calls the .NET backend with the caller's Entra ID
// access token so its Microsoft.Identity.Web middleware can validate the
// same role claims the frontend already checked (defense in depth per
// docs/final-report.md Section 10's layered enforcement model).
export async function callBackend<T>(
  path: string,
  accessToken: string | undefined,
): Promise<BackendCallResult<T>> {
  if (!accessToken) {
    return { ok: false, status: 401, error: "No access token in session." };
  }

  try {
    const res = await fetch(`${backendUrl}${path}`, {
      headers: { Authorization: `Bearer ${accessToken}` },
      cache: "no-store",
    });
    if (!res.ok) {
      return { ok: false, status: res.status, error: await res.text() };
    }
    return { ok: true, status: res.status, data: (await res.json()) as T };
  } catch (err) {
    return {
      ok: false,
      status: 0,
      error: err instanceof Error ? err.message : "Backend unreachable.",
    };
  }
}
