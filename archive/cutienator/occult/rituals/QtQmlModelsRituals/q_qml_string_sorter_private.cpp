//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlModels/6.12.0/QtQmlModels/private/qqmlstringsorter_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/qglobal.h>
#include <QtQmlModels/qtqmlmodelsglobal.h>
#include <QtQmlModels/private/qtqmlmodelsglobal_p.h>
#if QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)
#include <QtQmlModels/private/qtqmlmodelsglobal_p.h>
#if QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)
#include <QtQmlModels/QtQmlModels>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlModels/private/qqmlstringsorter_p.h>
#include <cstring>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#endif

//  A QQmlStringSorterPrivate that Python can take functions over in. Every QQmlStringSorterPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQQmlStringSorterPrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQQmlStringSorterPrivate : public QQmlStringSorterPrivate {
public:
  using QQmlStringSorterPrivate::QQmlStringSorterPrivate;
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
      CuteQQmlStringSorterPrivateCall0 cuteCall = reinterpret_cast<CuteQQmlStringSorterPrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QQmlStringSorter *QQmlStringSorterPrivate::q_func()
extern "C" Q_DECL_EXPORT
QQmlStringSorter *ritual_ZN23QQmlStringSorterPrivate6q_funcEv(
    QQmlStringSorterPrivate *self) {
  return self->q_func();
}

//  const QQmlStringSorter *QQmlStringSorterPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QQmlStringSorter *ritual_ZNK23QQmlStringSorterPrivate6q_funcEv(
    const QQmlStringSorterPrivate *self) {
  return self->q_func();
}

#endif  // QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)
#include <QtCore/qcollator.h>

//  QQmlStringSorterPrivate::QQmlStringSorterPrivate()
extern "C" Q_DECL_EXPORT
QQmlStringSorterPrivate *ritual_ZN23QQmlStringSorterPrivateC1Ev() {
  return new CuteQQmlStringSorterPrivate();
}

//  reads the data member QCollator QQmlStringSorterPrivate::m_collator
extern "C" Q_DECL_EXPORT
QCollator *ritual_get_23QQmlStringSorterPrivate10m_collator(
    QQmlStringSorterPrivate *self) {
  return &self->m_collator;
}

//  writes the data member QCollator QQmlStringSorterPrivate::m_collator
extern "C" Q_DECL_EXPORT
void ritual_set_23QQmlStringSorterPrivate10m_collator(
    QQmlStringSorterPrivate *self,
    const QCollator *value) {
  self->m_collator = *value;
}

#endif  // QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)

//  a Python function taken by a CuteQQmlStringSorterPrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQmlStringSorterPrivate(
    QQmlStringSorterPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQmlStringSorterPrivate *>(self)->take(key, call);
}

//  the QMetaType of QQmlStringSorterPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlStringSorterPrivate() {
  return new QMetaType(QMetaType::fromType<QQmlStringSorterPrivate>());
}

#endif  // QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)
