//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlextensionplugin_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQml/qtqmlglobal.h>
#include <QtQml/private/qtqmlglobal_p.h>
#if QT_DEPRECATED_SINCE(6, 3)
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#include <QtQml/qqmlextensionplugin.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmlextensionplugin_p.h>
#include <cstring>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  A QQmlExtensionPluginPrivate that Python can take functions over in. Every QQmlExtensionPluginPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQQmlExtensionPluginPrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQQmlExtensionPluginPrivate : public QQmlExtensionPluginPrivate {
public:
  using QQmlExtensionPluginPrivate::QQmlExtensionPluginPrivate;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQQmlExtensionPluginPrivateCall0 cuteCall = reinterpret_cast<CuteQQmlExtensionPluginPrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QQmlExtensionPlugin *QQmlExtensionPluginPrivate::q_func()
extern "C" Q_DECL_EXPORT
QQmlExtensionPlugin *ritual_ZN26QQmlExtensionPluginPrivate6q_funcEv(
    QQmlExtensionPluginPrivate *self) {
  return self->q_func();
}

//  const QQmlExtensionPlugin *QQmlExtensionPluginPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QQmlExtensionPlugin *ritual_ZNK26QQmlExtensionPluginPrivate6q_funcEv(
    const QQmlExtensionPluginPrivate *self) {
  return self->q_func();
}

//  QQmlExtensionPluginPrivate
//      *QQmlExtensionPluginPrivate::get(QQmlExtensionPlugin *e)
extern "C" Q_DECL_EXPORT
QQmlExtensionPluginPrivate *ritual_ZN26QQmlExtensionPluginPrivate3getEP19QQmlExtensionPlugin(
    QQmlExtensionPlugin *e) {
  return QQmlExtensionPluginPrivate::get(e);
}

#endif  // QT_DEPRECATED_SINCE(6, 3)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_DEPRECATED_SINCE(6, 3)
#include <QtCore/qurl.h>

//  QQmlExtensionPluginPrivate::QQmlExtensionPluginPrivate()
extern "C" Q_DECL_EXPORT
QQmlExtensionPluginPrivate *ritual_ZN26QQmlExtensionPluginPrivateC1Ev() {
  return new CuteQQmlExtensionPluginPrivate();
}

//  reads the data member QUrl QQmlExtensionPluginPrivate::baseUrl
extern "C" Q_DECL_EXPORT
QUrl *ritual_get_26QQmlExtensionPluginPrivate7baseUrl(
    QQmlExtensionPluginPrivate *self) {
  return &self->baseUrl;
}

//  writes the data member QUrl QQmlExtensionPluginPrivate::baseUrl
extern "C" Q_DECL_EXPORT
void ritual_set_26QQmlExtensionPluginPrivate7baseUrl(
    QQmlExtensionPluginPrivate *self,
    const QUrl *value) {
  self->baseUrl = *value;
}

#endif  // QT_DEPRECATED_SINCE(6, 3)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_DEPRECATED_SINCE(6, 3)

//  a Python function taken by a CuteQQmlExtensionPluginPrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQmlExtensionPluginPrivate(
    QQmlExtensionPluginPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQmlExtensionPluginPrivate *>(self)->take(key, call);
}

//  the QMetaType of QQmlExtensionPluginPrivate, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlExtensionPluginPrivate() {
  return new QMetaType(QMetaType::fromType<QQmlExtensionPluginPrivate>());
}

#endif  // QT_DEPRECATED_SINCE(6, 3)
