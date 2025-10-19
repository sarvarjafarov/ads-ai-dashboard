import Head from "next/head";

export default function Home() {
  return (
    <>
      <Head>
        <title>Ads AI Dashboard</title>
      </Head>
      <main
        style={{
          minHeight: "100vh",
          display: "flex",
          alignItems: "center",
          justifyContent: "center",
          fontFamily: "sans-serif",
        }}
      >
        <h1>Ads AI Dashboard</h1>
      </main>
    </>
  );
}
