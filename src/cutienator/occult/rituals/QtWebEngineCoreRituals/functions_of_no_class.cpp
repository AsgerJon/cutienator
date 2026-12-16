//  Written by hand on 2026-12-16, whole, and kept by hand; see
//  bin/dev_tooling/by_hand.txt. Qt's functions that belong to no class, of
//  QtWebEngineCore: one ritual for each form.
#include <QtWebEngineCore/qtwebenginecoreglobal.h>
#include <QtCore/qstring.h>
#include <QtCore/qurl.h>

//  const char *qWebEngineVersion()
extern "C" Q_DECL_EXPORT
QString *ritual_cute_q_web_engine_version() {
  return new QString(QString::fromUtf8(qWebEngineVersion()));
}

//  const char *qWebEngineChromiumVersion()
extern "C" Q_DECL_EXPORT
QString *ritual_cute_q_web_engine_chromium_version() {
  return new QString(QString::fromUtf8(qWebEngineChromiumVersion()));
}

//  const char *qWebEngineChromiumSecurityPatchVersion()
extern "C" Q_DECL_EXPORT
QString *ritual_cute_q_web_engine_chromium_security_patch_version() {
  return new QString(
      QString::fromUtf8(qWebEngineChromiumSecurityPatchVersion()));
}

//  const char *qWebEngineProcessName()
extern "C" Q_DECL_EXPORT
QString *ritual_cute_q_web_engine_process_name() {
  return new QString(QString::fromUtf8(qWebEngineProcessName()));
}

//  QString qWebEngineGetDomainAndRegistry(const QUrl &url)
extern "C" Q_DECL_EXPORT
QString *ritual_cute_q_web_engine_get_domain_and_registry(const QUrl *url) {
  return new QString(qWebEngineGetDomainAndRegistry(*url));
}

#include <QtWebEngineCore/qwebengineglobalsettings.h>

//  bool QWebEngineGlobalSettings::setDnsMode(DnsMode dnsMode)
extern "C" Q_DECL_EXPORT
bool ritual_cute_set_dns_mode(
    const QWebEngineGlobalSettings::DnsMode *dnsMode) {
  return QWebEngineGlobalSettings::setDnsMode(*dnsMode);
}
