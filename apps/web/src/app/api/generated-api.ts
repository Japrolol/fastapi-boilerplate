import axios, { type AxiosInstance } from "axios";

export type UserRole = "USER" | "ADMIN";

export type UserResponse = {
  id: string;
  email: string;
  username: string;
  fullName: string;
  role: UserRole;
  isActive: boolean;
  isSuperuser: boolean;
  lastLoginAt: string | null;
  createdAt: string;
  updatedAt: string;
};

export type UserLogin = {
  email: string;
  password: string;
};

export type UserRegister = {
  email: string;
  username: string;
  fullName: string;
  password: string;
};

export type Token = {
  accessToken: string;
  tokenType: string;
};

export class API {
  public instance: AxiosInstance;
  public api: {
    registerApiV1AuthRegisterPost: (
      data: UserRegister,
    ) => Promise<{ data: UserResponse }>;
    loginApiV1AuthLoginPost: (data: UserLogin) => Promise<{ data: Token }>;
    logoutApiV1AuthLogoutPost: () => Promise<{ data: { message: string } }>;
    getUserMeApiV1AuthMeGet: () => Promise<{ data: UserResponse }>;
  };

  constructor(baseURL?: string) {
    this.instance = axios.create({
      baseURL,
      withCredentials: true,
    });
    this.api = {
      registerApiV1AuthRegisterPost: (data: UserRegister) =>
        this.instance.post<UserResponse>("/api/v1/auth/register", data),
      loginApiV1AuthLoginPost: (data: UserLogin) =>
        this.instance.post<Token>("/api/v1/auth/login", data),
      logoutApiV1AuthLogoutPost: () =>
        this.instance.post<{ message: string }>("/api/v1/auth/logout"),
      getUserMeApiV1AuthMeGet: () =>
        this.instance.get<UserResponse>("/api/v1/auth/me"),
    };
  }
}
