//  Written by dev_tooling.RitualGenerator from the records of
//  QtWebView/6.12.0/QtWebView/private/qwebviewfactory_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtWebView/QtWebView>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWebView/private/qwebviewfactory_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qurl.h>
#include <QtCore/qstring.h>
#include <QtWebView/qwebviewloadinginfo.h>

//  QWebViewLoadingInfo QWebViewFactory::LoadingInfo::create(const QUrl &url,
//      QWebViewLoadingInfo::LoadStatus status, const QString &errorString)
extern "C" Q_DECL_EXPORT
QWebViewLoadingInfo *ritual_ZN15QWebViewFactory11LoadingInfo6createERK4QUrlN19QWebViewLoadingInfo10LoadStatusERK7QString(
    const QUrl *url,
    QWebViewLoadingInfo::LoadStatus status,
    const QString *errorString) {
  return new QWebViewLoadingInfo(
      QWebViewFactory::LoadingInfo::create(
          *url,
          status,
          *errorString));
}

//  QWebViewFactory::LoadingInfo::~LoadingInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QWebViewFactory11LoadingInfoD1Ev(
    QWebViewFactory::LoadingInfo *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QWebViewFactory::LoadingInfo::LoadingInfo()
extern "C" Q_DECL_EXPORT
QWebViewFactory::LoadingInfo *ritual_ZN15QWebViewFactory11LoadingInfoC1Ev() {
  return new QWebViewFactory::LoadingInfo();
}

//  QWebViewFactory::LoadingInfo::LoadingInfo(const
//      QWebViewFactory::LoadingInfo &other)
extern "C" Q_DECL_EXPORT
QWebViewFactory::LoadingInfo *ritual_ZN15QWebViewFactory11LoadingInfoC1ERKS0_(
    const QWebViewFactory::LoadingInfo *other) {
  return new QWebViewFactory::LoadingInfo(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QWebViewFactory::LoadingInfo, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QWebViewFactory_LoadingInfo() {
  return new QMetaType(QMetaType::fromType<QWebViewFactory::LoadingInfo>());
}
