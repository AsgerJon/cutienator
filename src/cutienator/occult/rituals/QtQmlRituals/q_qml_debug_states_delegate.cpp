//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmldebugstatesdelegate_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQml/qtqmlglobal.h>
#include <QtQml/private/qtqmlglobal_p.h>
#if !(!QT_CONFIG(qml_debug))
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmldebugstatesdelegate_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/qqmlproperty.h>
#include <QtCore/qvariant.h>
#include <QtCore/qstring.h>
#include <cstring>

//  A QQmlDebugStatesDelegate that Python can take functions over in. Every QQmlDebugStatesDelegate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !(!QT_CONFIG(qml_debug))
typedef void (*CuteQQmlDebugStatesDelegateCall0)(const void *, bool, const QList<QPointer<QObject>> *, int *);
#endif  // !(!QT_CONFIG(qml_debug))
#if !(!QT_CONFIG(qml_debug))
typedef void (*CuteQQmlDebugStatesDelegateCall1)(const void *, QQmlContext *, const QQmlProperty *, const QVariant *, bool, const QString *, int, int, bool *, int *);
#endif  // !(!QT_CONFIG(qml_debug))
#if !(!QT_CONFIG(qml_debug))
typedef bool (*CuteQQmlDebugStatesDelegateCall2)(const void *, QObject *, const QString *, const QVariant *, bool, int *);
#endif  // !(!QT_CONFIG(qml_debug))
#if !(!QT_CONFIG(qml_debug))
typedef void (*CuteQQmlDebugStatesDelegateCall3)(const void *, QObject *, const QString *, int *);
#endif  // !(!QT_CONFIG(qml_debug))
class CuteQQmlDebugStatesDelegate : public QQmlDebugStatesDelegate {
public:
  using QQmlDebugStatesDelegate::QQmlDebugStatesDelegate;
  void *taken[4] = {};

  bool take(const char *key, void *call) {
#if !(!QT_CONFIG(qml_debug))
    if (!std::strcmp(key, "_ZN23QQmlDebugStatesDelegate15buildStatesListEbRK5QListI8QPointerI7QObjectEE")) {
      taken[0] = call;
      return true;
    }
#endif  // !(!QT_CONFIG(qml_debug))
#if !(!QT_CONFIG(qml_debug))
    if (!std::strcmp(key, "_ZN23QQmlDebugStatesDelegate13updateBindingEP11QQmlContextRK12QQmlPropertyRK8QVariantbRK7QStringiiPb")) {
      taken[1] = call;
      return true;
    }
#endif  // !(!QT_CONFIG(qml_debug))
#if !(!QT_CONFIG(qml_debug))
    if (!std::strcmp(key, "_ZN23QQmlDebugStatesDelegate28setBindingForInvalidPropertyEP7QObjectRK7QStringRK8QVariantb")) {
      taken[2] = call;
      return true;
    }
#endif  // !(!QT_CONFIG(qml_debug))
#if !(!QT_CONFIG(qml_debug))
    if (!std::strcmp(key, "_ZN23QQmlDebugStatesDelegate30resetBindingForInvalidPropertyEP7QObjectRK7QString")) {
      taken[3] = call;
      return true;
    }
#endif  // !(!QT_CONFIG(qml_debug))
    return false;
  }

#if !(!QT_CONFIG(qml_debug))
  //  void QQmlDebugStatesDelegate::buildStatesList(bool cleanList, const
  //      QList<QPointer<QObject>> &instances)
  void buildStatesList(
      bool cleanList,
      const QList<QPointer<QObject>> &instances) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQQmlDebugStatesDelegateCall0 cuteCall = reinterpret_cast<CuteQQmlDebugStatesDelegateCall0>(taken[0]);
      cuteCall(this, cleanList, &instances, &cuteHandled);
      if (cuteHandled) return;
    }
  }
#endif  // !(!QT_CONFIG(qml_debug))

#if !(!QT_CONFIG(qml_debug))
  //  void QQmlDebugStatesDelegate::updateBinding(QQmlContext *context,
  //      const QQmlProperty &property, const QVariant &expression, bool
  //      isLiteralValue, const QString &fileName, int line, int column,
  //      bool *inBaseState)
  void updateBinding(
      QQmlContext *context,
      const QQmlProperty &property,
      const QVariant &expression,
      bool isLiteralValue,
      const QString &fileName,
      int line,
      int column,
      bool *inBaseState) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQQmlDebugStatesDelegateCall1 cuteCall = reinterpret_cast<CuteQQmlDebugStatesDelegateCall1>(taken[1]);
      cuteCall(this, context, &property, &expression, isLiteralValue, &fileName, line, column, inBaseState, &cuteHandled);
      if (cuteHandled) return;
    }
  }
#endif  // !(!QT_CONFIG(qml_debug))

#if !(!QT_CONFIG(qml_debug))
  //  bool QQmlDebugStatesDelegate::setBindingForInvalidProperty(QObject
  //      *object, const QString &propertyName, const QVariant &expression,
  //      bool isLiteralValue)
  bool setBindingForInvalidProperty(
      QObject *object,
      const QString &propertyName,
      const QVariant &expression,
      bool isLiteralValue) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQQmlDebugStatesDelegateCall2 cuteCall = reinterpret_cast<CuteQQmlDebugStatesDelegateCall2>(taken[2]);
      bool cuteGiven = cuteCall(this, object, &propertyName, &expression, isLiteralValue, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }
#endif  // !(!QT_CONFIG(qml_debug))

#if !(!QT_CONFIG(qml_debug))
  //  void QQmlDebugStatesDelegate::resetBindingForInvalidProperty(QObject
  //      *object, const QString &propertyName)
  void resetBindingForInvalidProperty(
      QObject *object,
      const QString &propertyName) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQQmlDebugStatesDelegateCall3 cuteCall = reinterpret_cast<CuteQQmlDebugStatesDelegateCall3>(taken[3]);
      cuteCall(this, object, &propertyName, &cuteHandled);
      if (cuteHandled) return;
    }
  }
#endif  // !(!QT_CONFIG(qml_debug))
};

//  QQmlDebugStatesDelegate::~QQmlDebugStatesDelegate()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQmlDebugStatesDelegateD1Ev(QQmlDebugStatesDelegate *self) {
  delete self;
}

//  void QQmlDebugStatesDelegate::buildStatesList(bool cleanList, const
//      QList<QPointer<QObject>> &instances)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQmlDebugStatesDelegate15buildStatesListEbRK5QListI8QPointerI7QObjectEE(
    QQmlDebugStatesDelegate *self,
    bool cleanList,
    const QList<QPointer<QObject>> *instances) {
  self->buildStatesList(cleanList, *instances);
}

//  void QQmlDebugStatesDelegate::updateBinding(QQmlContext *context, const
//      QQmlProperty &property, const QVariant &expression, bool
//      isLiteralValue, const QString &fileName, int line, int column, bool
//      *inBaseState)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQmlDebugStatesDelegate13updateBindingEP11QQmlContextRK12QQmlPropertyRK8QVariantbRK7QStringiiPb(
    QQmlDebugStatesDelegate *self,
    QQmlContext *context,
    const QQmlProperty *property,
    const QVariant *expression,
    bool isLiteralValue,
    const QString *fileName,
    int line,
    int column,
    bool *inBaseState) {
  self->updateBinding(
      context,
      *property,
      *expression,
      isLiteralValue,
      *fileName,
      line,
      column,
      inBaseState);
}

//  bool QQmlDebugStatesDelegate::setBindingForInvalidProperty(QObject
//      *object, const QString &propertyName, const QVariant &expression,
//      bool isLiteralValue)
extern "C" Q_DECL_EXPORT
bool ritual_ZN23QQmlDebugStatesDelegate28setBindingForInvalidPropertyEP7QObjectRK7QStringRK8QVariantb(
    QQmlDebugStatesDelegate *self,
    QObject *object,
    const QString *propertyName,
    const QVariant *expression,
    bool isLiteralValue) {
  return self->setBindingForInvalidProperty(
      object,
      *propertyName,
      *expression,
      isLiteralValue);
}

//  void QQmlDebugStatesDelegate::resetBindingForInvalidProperty(QObject
//      *object, const QString &propertyName)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQmlDebugStatesDelegate30resetBindingForInvalidPropertyEP7QObjectRK7QString(
    QQmlDebugStatesDelegate *self,
    QObject *object,
    const QString *propertyName) {
  self->resetBindingForInvalidProperty(object, *propertyName);
}

//  a Python function taken by a CuteQQmlDebugStatesDelegate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQmlDebugStatesDelegate(
    QQmlDebugStatesDelegate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQmlDebugStatesDelegate *>(self)->take(key, call);
}

#endif  // !(!QT_CONFIG(qml_debug))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !(!QT_CONFIG(qml_debug))

//  QQmlDebugStatesDelegate::QQmlDebugStatesDelegate()
extern "C" Q_DECL_EXPORT
QQmlDebugStatesDelegate *ritual_ZN23QQmlDebugStatesDelegateC1Ev() {
  return new CuteQQmlDebugStatesDelegate();
}

//  the QMetaType of QQmlDebugStatesDelegate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlDebugStatesDelegate() {
  return new QMetaType(QMetaType::fromType<QQmlDebugStatesDelegate>());
}

#endif  // !(!QT_CONFIG(qml_debug))
