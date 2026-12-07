//  Written by dev_tooling.RitualGenerator from the records of
//  QtWebView/qwebviewloadinginfo.h, Qt 6.12.0. Changes made here are lost.
#include <QtWebView/qwebviewloadinginfo.h>
#include <QtCore/qurl.h>
#include <QtCore/qstring.h>
#include <QtCore/qdebug.h>

//  QWebViewLoadingInfo::QWebViewLoadingInfo()
extern "C" Q_DECL_EXPORT
QWebViewLoadingInfo *ritual_ZN19QWebViewLoadingInfoC1Ev() {
  return new QWebViewLoadingInfo();
}

//  QWebViewLoadingInfo::QWebViewLoadingInfo(const QWebViewLoadingInfo
//      &other)
extern "C" Q_DECL_EXPORT
QWebViewLoadingInfo *ritual_ZN19QWebViewLoadingInfoC1ERKS_(
    const QWebViewLoadingInfo *other) {
  return new QWebViewLoadingInfo(*other);
}

//  QWebViewLoadingInfo &QWebViewLoadingInfo::operator=(const
//      QWebViewLoadingInfo &other)
extern "C" Q_DECL_EXPORT
QWebViewLoadingInfo *ritual_ZN19QWebViewLoadingInfoaSERKS_(
    QWebViewLoadingInfo *self,
    const QWebViewLoadingInfo *other) {
  return &(self->operator=(*other));
}

//  QWebViewLoadingInfo::QWebViewLoadingInfo(QWebViewLoadingInfo &&other)
extern "C" Q_DECL_EXPORT
QWebViewLoadingInfo *ritual_ZN19QWebViewLoadingInfoC1EOS_(
    QWebViewLoadingInfo *other) {
  return new QWebViewLoadingInfo(std::move(*other));
}

//  QWebViewLoadingInfo &QWebViewLoadingInfo::operator=(QWebViewLoadingInfo
//      &&other)
extern "C" Q_DECL_EXPORT
QWebViewLoadingInfo *ritual_ZN19QWebViewLoadingInfoaSEOS_(
    QWebViewLoadingInfo *self,
    QWebViewLoadingInfo *other) {
  return &(self->operator=(std::move(*other)));
}

//  QWebViewLoadingInfo::~QWebViewLoadingInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QWebViewLoadingInfoD1Ev(QWebViewLoadingInfo *self) {
  delete self;
}

//  void QWebViewLoadingInfo::swap(QWebViewLoadingInfo &other)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QWebViewLoadingInfo4swapERS_(
    QWebViewLoadingInfo *self,
    QWebViewLoadingInfo *other) {
  self->swap(*other);
}

//  QUrl QWebViewLoadingInfo::url() const
extern "C" Q_DECL_EXPORT
QUrl *ritual_ZNK19QWebViewLoadingInfo3urlEv(
    const QWebViewLoadingInfo *self) {
  return new QUrl(self->url());
}

//  LoadStatus QWebViewLoadingInfo::status() const
extern "C" Q_DECL_EXPORT
QWebViewLoadingInfo::LoadStatus ritual_ZNK19QWebViewLoadingInfo6statusEv(
    const QWebViewLoadingInfo *self) {
  return self->status();
}

//  QString QWebViewLoadingInfo::errorString() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK19QWebViewLoadingInfo11errorStringEv(
    const QWebViewLoadingInfo *self) {
  return new QString(self->errorString());
}

#if !defined(QT_NO_DEBUG_STREAM)
//  QDebug operator<<(QDebug ds, const QWebViewLoadingInfo &info)
extern "C" Q_DECL_EXPORT
QDebug *ritual_Zls6QDebugRK19QWebViewLoadingInfo(
    const QDebug *ds,
    const QWebViewLoadingInfo *info) {
  return new QDebug(operator<<(*ds, *info));
}
#endif  // !defined(QT_NO_DEBUG_STREAM)

//  QWebViewLoadingInfo::QWebViewLoadingInfo(const QUrl &url, LoadStatus
//      status, const QString &errorString)
extern "C" Q_DECL_EXPORT
QWebViewLoadingInfo *ritual_ZN19QWebViewLoadingInfoC1ERK4QUrlNS_10LoadStatusERK7QString(
    const QUrl *url,
    QWebViewLoadingInfo::LoadStatus status,
    const QString *errorString) {
  return new QWebViewLoadingInfo(*url, status, *errorString);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member LoadStatus QWebViewLoadingInfo::m_status
extern "C" Q_DECL_EXPORT
QWebViewLoadingInfo::LoadStatus ritual_get_19QWebViewLoadingInfo8m_status(
    QWebViewLoadingInfo *self) {
  return self->m_status;
}

//  writes the data member LoadStatus QWebViewLoadingInfo::m_status
extern "C" Q_DECL_EXPORT
void ritual_set_19QWebViewLoadingInfo8m_status(
    QWebViewLoadingInfo *self,
    QWebViewLoadingInfo::LoadStatus value) {
  self->m_status = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QWebViewLoadingInfo, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QWebViewLoadingInfo() {
  return new QMetaType(QMetaType::fromType<QWebViewLoadingInfo>());
}

//  the meta-object moc wrote for QWebViewLoadingInfo, which Qt marks
//      Q_GADGET
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QWebViewLoadingInfo() {
  return &QWebViewLoadingInfo::staticMetaObject;
}
