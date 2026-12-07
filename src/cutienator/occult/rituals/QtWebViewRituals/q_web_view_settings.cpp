//  Written by dev_tooling.RitualGenerator from the records of
//  QtWebView/qwebviewsettings.h, Qt 6.12.0. Changes made here are lost.
#include <QtWebView/qwebviewsettings.h>

//  bool QWebViewSettings::testAttribute(WebAttribute attribute) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK16QWebViewSettings13testAttributeENS_12WebAttributeE(
    const QWebViewSettings *self,
    QWebViewSettings::WebAttribute attribute) {
  return self->testAttribute(attribute);
}

//  void QWebViewSettings::setAttribute(WebAttribute attribute, bool value)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QWebViewSettings12setAttributeENS_12WebAttributeEb(
    QWebViewSettings *self,
    QWebViewSettings::WebAttribute attribute,
    bool value) {
  self->setAttribute(attribute, value);
}

//  void QWebViewSettings::doSetAttribute(WebAttribute a, bool v)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QWebViewSettings14doSetAttributeENS_12WebAttributeEb(
    QWebViewSettings *self,
    QWebViewSettings::WebAttribute a,
    bool v) {
  self->doSetAttribute(a, v);
}

//  bool QWebViewSettings::doTestAttribute(WebAttribute a) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK16QWebViewSettings15doTestAttributeENS_12WebAttributeE(
    const QWebViewSettings *self,
    QWebViewSettings::WebAttribute a) {
  return self->doTestAttribute(a);
}

//  QWebViewSettings::~QWebViewSettings()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QWebViewSettingsD1Ev(QWebViewSettings *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QWebViewSettings, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QWebViewSettings() {
  return new QMetaType(QMetaType::fromType<QWebViewSettings>());
}

//  the meta-object moc wrote for QWebViewSettings, which Qt marks Q_GADGET
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QWebViewSettings() {
  return &QWebViewSettings::staticMetaObject;
}
