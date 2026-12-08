//  Written by dev_tooling.RitualGenerator from the records of
//  QtScxml/6.12.0/QtScxml/private/qscxmlcppdatamodel_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtScxml/private/qscxmlglobals_p.h>
#include <QtScxml/QtScxml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtScxml/private/qscxmlcppdatamodel_p.h>
#include <cstring>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtScxml/qscxmlevent.h>

//  A QScxmlCppDataModelPrivate that Python can take functions over in. Every QScxmlCppDataModelPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQScxmlCppDataModelPrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQScxmlCppDataModelPrivate : public QScxmlCppDataModelPrivate {
public:
  using QScxmlCppDataModelPrivate::QScxmlCppDataModelPrivate;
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
      CuteQScxmlCppDataModelPrivateCall0 cuteCall = reinterpret_cast<CuteQScxmlCppDataModelPrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QScxmlCppDataModelPrivate::QScxmlCppDataModelPrivate()
extern "C" Q_DECL_EXPORT
QScxmlCppDataModelPrivate *ritual_ZN25QScxmlCppDataModelPrivateC1Ev() {
  return new CuteQScxmlCppDataModelPrivate();
}

//  reads the data member QScxmlEvent QScxmlCppDataModelPrivate::event
extern "C" Q_DECL_EXPORT
QScxmlEvent *ritual_get_25QScxmlCppDataModelPrivate5event(
    QScxmlCppDataModelPrivate *self) {
  return &self->event;
}

//  writes the data member QScxmlEvent QScxmlCppDataModelPrivate::event
extern "C" Q_DECL_EXPORT
void ritual_set_25QScxmlCppDataModelPrivate5event(
    QScxmlCppDataModelPrivate *self,
    const QScxmlEvent *value) {
  self->event = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  a Python function taken by a CuteQScxmlCppDataModelPrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QScxmlCppDataModelPrivate(
    QScxmlCppDataModelPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQScxmlCppDataModelPrivate *>(self)->take(key, call);
}

//  the QMetaType of QScxmlCppDataModelPrivate, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QScxmlCppDataModelPrivate() {
  return new QMetaType(QMetaType::fromType<QScxmlCppDataModelPrivate>());
}
