//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmljavascriptexpression_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmljavascriptexpression_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQmlPropertyCapture::QQmlPropertyCapture(QQmlEngine *engine,
//      QQmlJavaScriptExpression *e, QQmlJavaScriptExpression::DeleteWatcher
//      *w)
extern "C" Q_DECL_EXPORT
QQmlPropertyCapture *ritual_ZN19QQmlPropertyCaptureC1EP10QQmlEngineP24QQmlJavaScriptExpressionPNS2_13DeleteWatcherE(
    QQmlEngine *engine,
    QQmlJavaScriptExpression *e,
    QQmlJavaScriptExpression::DeleteWatcher *w) {
  return new QQmlPropertyCapture(engine, e, w);
}

//  QQmlPropertyCapture::~QQmlPropertyCapture()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQmlPropertyCaptureD1Ev(QQmlPropertyCapture *self) {
  delete self;
}

//  void QQmlPropertyCapture::captureProperty(QQmlNotifier *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQmlPropertyCapture15capturePropertyEP12QQmlNotifier(
    QQmlPropertyCapture *self,
    QQmlNotifier *a0) {
  self->captureProperty(a0);
}

//  void QQmlPropertyCapture::captureProperty(QObject *a0, int a1, int a2,
//      bool doNotify)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQmlPropertyCapture15capturePropertyEP7QObjectiib(
    QQmlPropertyCapture *self,
    QObject *a0,
    int a1,
    int a2,
    bool doNotify) {
  self->captureProperty(a0, a1, a2, doNotify);
}

//  void QQmlPropertyCapture::captureProperty(QObject *a0, const
//      QQmlPropertyCache *a1, const QQmlPropertyData *a2, bool doNotify)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQmlPropertyCapture15capturePropertyEP7QObjectPK17QQmlPropertyCachePK16QQmlPropertyDatab(
    QQmlPropertyCapture *self,
    QObject *a0,
    const QQmlPropertyCache *a1,
    const QQmlPropertyData *a2,
    bool doNotify) {
  self->captureProperty(a0, a1, a2, doNotify);
}

//  void QQmlPropertyCapture::captureTranslation()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQmlPropertyCapture18captureTranslationEv(
    QQmlPropertyCapture *self) {
  self->captureTranslation();
}

//  void QQmlPropertyCapture::captureBindableProperty(QObject *o, const
//      QMetaObject *metaObjectForBindable, int c)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQmlPropertyCapture23captureBindablePropertyEP7QObjectPK11QMetaObjecti(
    QQmlPropertyCapture *self,
    QObject *o,
    const QMetaObject *metaObjectForBindable,
    int c) {
  self->captureBindableProperty(o, metaObjectForBindable, c);
}

//  void QQmlPropertyCapture::captureNonBindableProperty(QObject *o, int n,
//      int c, bool doNotify)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQmlPropertyCapture26captureNonBindablePropertyEP7QObjectiib(
    QQmlPropertyCapture *self,
    QObject *o,
    int n,
    int c,
    bool doNotify) {
  self->captureNonBindableProperty(o, n, c, doNotify);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlPropertyCapture::QQmlPropertyCapture(const QQmlPropertyCapture
//      &other)
extern "C" Q_DECL_EXPORT
QQmlPropertyCapture *ritual_ZN19QQmlPropertyCaptureC1ERKS_(
    const QQmlPropertyCapture *other) {
  return new QQmlPropertyCapture(*other);
}

//  reads the data member QQmlEngine * QQmlPropertyCapture::engine
extern "C" Q_DECL_EXPORT
QQmlEngine *ritual_get_19QQmlPropertyCapture6engine(
    QQmlPropertyCapture *self) {
  return self->engine;
}

//  writes the data member QQmlEngine * QQmlPropertyCapture::engine
extern "C" Q_DECL_EXPORT
void ritual_set_19QQmlPropertyCapture6engine(
    QQmlPropertyCapture *self,
    QQmlEngine *value) {
  self->engine = value;
}

//  reads the data member QQmlJavaScriptExpression *
//      QQmlPropertyCapture::expression
extern "C" Q_DECL_EXPORT
QQmlJavaScriptExpression *ritual_get_19QQmlPropertyCapture10expression(
    QQmlPropertyCapture *self) {
  return self->expression;
}

//  writes the data member QQmlJavaScriptExpression *
//      QQmlPropertyCapture::expression
extern "C" Q_DECL_EXPORT
void ritual_set_19QQmlPropertyCapture10expression(
    QQmlPropertyCapture *self,
    QQmlJavaScriptExpression *value) {
  self->expression = value;
}

//  reads the data member QQmlJavaScriptExpression::DeleteWatcher *
//      QQmlPropertyCapture::watcher
extern "C" Q_DECL_EXPORT
QQmlJavaScriptExpression::DeleteWatcher *ritual_get_19QQmlPropertyCapture7watcher(
    QQmlPropertyCapture *self) {
  return self->watcher;
}

//  writes the data member QQmlJavaScriptExpression::DeleteWatcher *
//      QQmlPropertyCapture::watcher
extern "C" Q_DECL_EXPORT
void ritual_set_19QQmlPropertyCapture7watcher(
    QQmlPropertyCapture *self,
    QQmlJavaScriptExpression::DeleteWatcher *value) {
  self->watcher = value;
}

//  reads the data member QStringList * QQmlPropertyCapture::errorString
extern "C" Q_DECL_EXPORT
QStringList *ritual_get_19QQmlPropertyCapture11errorString(
    QQmlPropertyCapture *self) {
  return self->errorString;
}

//  writes the data member QStringList * QQmlPropertyCapture::errorString
extern "C" Q_DECL_EXPORT
void ritual_set_19QQmlPropertyCapture11errorString(
    QQmlPropertyCapture *self,
    QStringList *value) {
  self->errorString = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlPropertyCapture, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlPropertyCapture() {
  return new QMetaType(QMetaType::fromType<QQmlPropertyCapture>());
}
