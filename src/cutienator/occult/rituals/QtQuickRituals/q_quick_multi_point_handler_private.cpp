//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickmultipointhandler_p_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquickmultipointhandler_p.h>
#include <QtQuick/private/qquickmultipointhandler_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>

//  A QQuickMultiPointHandlerPrivate that Python can take functions over in. Every QQuickMultiPointHandlerPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQQuickMultiPointHandlerPrivateCall0)(const void *, QQuickItem *, QQuickItem *, int *);
typedef void (*CuteQQuickMultiPointHandlerPrivateCall1)(const void *, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQQuickMultiPointHandlerPrivateCall2)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQQuickMultiPointHandlerPrivate : public QQuickMultiPointHandlerPrivate {
public:
  using QQuickMultiPointHandlerPrivate::QQuickMultiPointHandlerPrivate;
  void *taken[3] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN27QQuickPointerHandlerPrivate15onParentChangedEP10QQuickItemS1_")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN27QQuickPointerHandlerPrivate16onEnabledChangedEv")) {
      taken[1] = call;
      return true;
    }
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[2] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

  //  void QQuickPointerHandlerPrivate::onParentChanged(QQuickItem *a0,
  //      QQuickItem *a1)
  void onParentChanged(QQuickItem *a0, QQuickItem *a1) override {
    if (taken[0]) {
      int handled = 0;
      CuteQQuickMultiPointHandlerPrivateCall0 call = reinterpret_cast<CuteQQuickMultiPointHandlerPrivateCall0>(taken[0]);
      call(this, a0, a1, &handled);
      if (handled) return;
    }
    QQuickPointerHandlerPrivate::onParentChanged(a0, a1);
  }

  //  void QQuickPointerHandlerPrivate::onEnabledChanged()
  void onEnabledChanged() override {
    if (taken[1]) {
      int handled = 0;
      CuteQQuickMultiPointHandlerPrivateCall1 call = reinterpret_cast<CuteQQuickMultiPointHandlerPrivateCall1>(taken[1]);
      call(this, &handled);
      if (handled) return;
    }
    QQuickPointerHandlerPrivate::onEnabledChanged();
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[2]) {
      int handled = 0;
      CuteQQuickMultiPointHandlerPrivateCall2 call = reinterpret_cast<CuteQQuickMultiPointHandlerPrivateCall2>(taken[2]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QQuickMultiPointHandler *QQuickMultiPointHandlerPrivate::q_func()
extern "C" Q_DECL_EXPORT
QQuickMultiPointHandler *ritual_ZN30QQuickMultiPointHandlerPrivate6q_funcEv(
    QQuickMultiPointHandlerPrivate *self) {
  return self->q_func();
}

//  const QQuickMultiPointHandler *QQuickMultiPointHandlerPrivate::q_func()
//      const
extern "C" Q_DECL_EXPORT
const QQuickMultiPointHandler *ritual_ZNK30QQuickMultiPointHandlerPrivate6q_funcEv(
    const QQuickMultiPointHandlerPrivate *self) {
  return self->q_func();
}

//  QQuickMultiPointHandlerPrivate
//      *QQuickMultiPointHandlerPrivate::get(QQuickMultiPointHandler *q)
extern "C" Q_DECL_EXPORT
QQuickMultiPointHandlerPrivate *ritual_ZN30QQuickMultiPointHandlerPrivate3getEP23QQuickMultiPointHandler(
    QQuickMultiPointHandler *q) {
  return QQuickMultiPointHandlerPrivate::get(q);
}

//  const QQuickMultiPointHandlerPrivate
//      *QQuickMultiPointHandlerPrivate::get(const QQuickMultiPointHandler
//      *q)
extern "C" Q_DECL_EXPORT
const QQuickMultiPointHandlerPrivate *ritual_ZN30QQuickMultiPointHandlerPrivate3getEPK23QQuickMultiPointHandler(
    const QQuickMultiPointHandler *q) {
  return QQuickMultiPointHandlerPrivate::get(q);
}

//  QQuickMultiPointHandlerPrivate::QQuickMultiPointHandlerPrivate(int
//      minPointCount, int maxPointCount)
extern "C" Q_DECL_EXPORT
QQuickMultiPointHandlerPrivate *ritual_ZN30QQuickMultiPointHandlerPrivateC1Eii(
    int minPointCount,
    int maxPointCount) {
  return new CuteQQuickMultiPointHandlerPrivate(
      minPointCount,
      maxPointCount);
}

//  QMetaProperty &QQuickMultiPointHandlerPrivate::xMetaProperty() const
extern "C" Q_DECL_EXPORT
QMetaProperty *ritual_ZNK30QQuickMultiPointHandlerPrivate13xMetaPropertyEv(
    const QQuickMultiPointHandlerPrivate *self) {
  return &(self->xMetaProperty());
}

//  QMetaProperty &QQuickMultiPointHandlerPrivate::yMetaProperty() const
extern "C" Q_DECL_EXPORT
QMetaProperty *ritual_ZNK30QQuickMultiPointHandlerPrivate13yMetaPropertyEv(
    const QQuickMultiPointHandlerPrivate *self) {
  return &(self->yMetaProperty());
}

//  a Python function taken by a CuteQQuickMultiPointHandlerPrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuickMultiPointHandlerPrivate(
    QQuickMultiPointHandlerPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuickMultiPointHandlerPrivate *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQuick/private/qquickhandlerpoint_p.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>

//  reads the data member QList<QQuickHandlerPoint>
//      QQuickMultiPointHandlerPrivate::currentPoints
extern "C" Q_DECL_EXPORT
QList<QQuickHandlerPoint> *ritual_get_30QQuickMultiPointHandlerPrivate13currentPoints(
    QQuickMultiPointHandlerPrivate *self) {
  return &self->currentPoints;
}

//  writes the data member QList<QQuickHandlerPoint>
//      QQuickMultiPointHandlerPrivate::currentPoints
extern "C" Q_DECL_EXPORT
void ritual_set_30QQuickMultiPointHandlerPrivate13currentPoints(
    QQuickMultiPointHandlerPrivate *self,
    const QList<QQuickHandlerPoint> *value) {
  self->currentPoints = *value;
}

//  reads the data member QQuickHandlerPoint
//      QQuickMultiPointHandlerPrivate::centroid
extern "C" Q_DECL_EXPORT
QQuickHandlerPoint *ritual_get_30QQuickMultiPointHandlerPrivate8centroid(
    QQuickMultiPointHandlerPrivate *self) {
  return &self->centroid;
}

//  writes the data member QQuickHandlerPoint
//      QQuickMultiPointHandlerPrivate::centroid
extern "C" Q_DECL_EXPORT
void ritual_set_30QQuickMultiPointHandlerPrivate8centroid(
    QQuickMultiPointHandlerPrivate *self,
    const QQuickHandlerPoint *value) {
  self->centroid = *value;
}

//  reads the data member int
//      QQuickMultiPointHandlerPrivate::minimumPointCount
extern "C" Q_DECL_EXPORT
int ritual_get_30QQuickMultiPointHandlerPrivate17minimumPointCount(
    QQuickMultiPointHandlerPrivate *self) {
  return self->minimumPointCount;
}

//  writes the data member int
//      QQuickMultiPointHandlerPrivate::minimumPointCount
extern "C" Q_DECL_EXPORT
void ritual_set_30QQuickMultiPointHandlerPrivate17minimumPointCount(
    QQuickMultiPointHandlerPrivate *self,
    int value) {
  self->minimumPointCount = value;
}

//  reads the data member int
//      QQuickMultiPointHandlerPrivate::maximumPointCount
extern "C" Q_DECL_EXPORT
int ritual_get_30QQuickMultiPointHandlerPrivate17maximumPointCount(
    QQuickMultiPointHandlerPrivate *self) {
  return self->maximumPointCount;
}

//  writes the data member int
//      QQuickMultiPointHandlerPrivate::maximumPointCount
extern "C" Q_DECL_EXPORT
void ritual_set_30QQuickMultiPointHandlerPrivate17maximumPointCount(
    QQuickMultiPointHandlerPrivate *self,
    int value) {
  self->maximumPointCount = value;
}

//  reads the data member QMetaProperty
//      QQuickMultiPointHandlerPrivate::xProperty
extern "C" Q_DECL_EXPORT
QMetaProperty *ritual_get_30QQuickMultiPointHandlerPrivate9xProperty(
    QQuickMultiPointHandlerPrivate *self) {
  return &self->xProperty;
}

//  writes the data member QMetaProperty
//      QQuickMultiPointHandlerPrivate::xProperty
extern "C" Q_DECL_EXPORT
void ritual_set_30QQuickMultiPointHandlerPrivate9xProperty(
    QQuickMultiPointHandlerPrivate *self,
    const QMetaProperty *value) {
  self->xProperty = *value;
}

//  reads the data member QMetaProperty
//      QQuickMultiPointHandlerPrivate::yProperty
extern "C" Q_DECL_EXPORT
QMetaProperty *ritual_get_30QQuickMultiPointHandlerPrivate9yProperty(
    QQuickMultiPointHandlerPrivate *self) {
  return &self->yProperty;
}

//  writes the data member QMetaProperty
//      QQuickMultiPointHandlerPrivate::yProperty
extern "C" Q_DECL_EXPORT
void ritual_set_30QQuickMultiPointHandlerPrivate9yProperty(
    QQuickMultiPointHandlerPrivate *self,
    const QMetaProperty *value) {
  self->yProperty = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuickMultiPointHandlerPrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickMultiPointHandlerPrivate() {
  return new QMetaType(QMetaType::fromType<QQuickMultiPointHandlerPrivate>());
}
