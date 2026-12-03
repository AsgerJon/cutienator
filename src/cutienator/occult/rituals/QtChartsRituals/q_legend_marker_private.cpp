//  Written by dev_tooling.RitualGenerator from the records of
//  QtCharts/6.12.0/QtCharts/private/qlegendmarker_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCharts/6.12.0/QtCharts/private/qchartglobal_p.h>
#include <QtCharts/qlegendmarker.h>
#include <QtCharts/QtCharts>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCharts/6.12.0/QtCharts/private/qlegendmarker_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QLegendMarkerPrivate that Python can take functions over in. Every QLegendMarkerPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void * (*CuteQLegendMarkerPrivateCall0)(const void *, int *);
typedef void * (*CuteQLegendMarkerPrivateCall1)(const void *, int *);
typedef void (*CuteQLegendMarkerPrivateCall2)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQLegendMarkerPrivateCall3)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQLegendMarkerPrivateCall4)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQLegendMarkerPrivateCall5)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQLegendMarkerPrivateCall6)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQLegendMarkerPrivateCall7)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQLegendMarkerPrivateCall8)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQLegendMarkerPrivateCall9)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQLegendMarkerPrivate : public QLegendMarkerPrivate {
public:
  using QLegendMarkerPrivate::QLegendMarkerPrivate;
  void *taken[10] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN20QLegendMarkerPrivate6seriesEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QLegendMarkerPrivate13relatedObjectEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QLegendMarkerPrivate7updatedEv")) {
      taken[2] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[7] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[8] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[9] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  QAbstractSeries *QLegendMarkerPrivate::series()
  QAbstractSeries *series() override {
    if (taken[0]) {
      int handled = 0;
      CuteQLegendMarkerPrivateCall0 call = reinterpret_cast<CuteQLegendMarkerPrivateCall0>(taken[0]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QAbstractSeries *>(given);
    }
    return {};
  }

  //  QObject *QLegendMarkerPrivate::relatedObject()
  QObject *relatedObject() override {
    if (taken[1]) {
      int handled = 0;
      CuteQLegendMarkerPrivateCall1 call = reinterpret_cast<CuteQLegendMarkerPrivateCall1>(taken[1]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QObject *>(given);
    }
    return {};
  }

  //  void QLegendMarkerPrivate::updated()
  void updated() override {
    if (taken[2]) {
      int handled = 0;
      CuteQLegendMarkerPrivateCall2 call = reinterpret_cast<CuteQLegendMarkerPrivateCall2>(taken[2]);
      call(this, &handled);
      if (handled) return;
    }
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[3]) {
      int handled = 0;
      CuteQLegendMarkerPrivateCall3 call = reinterpret_cast<CuteQLegendMarkerPrivateCall3>(taken[3]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[4]) {
      int handled = 0;
      CuteQLegendMarkerPrivateCall4 call = reinterpret_cast<CuteQLegendMarkerPrivateCall4>(taken[4]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[5]) {
      int handled = 0;
      CuteQLegendMarkerPrivateCall5 call = reinterpret_cast<CuteQLegendMarkerPrivateCall5>(taken[5]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[6]) {
      int handled = 0;
      CuteQLegendMarkerPrivateCall6 call = reinterpret_cast<CuteQLegendMarkerPrivateCall6>(taken[6]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[7]) {
      int handled = 0;
      CuteQLegendMarkerPrivateCall7 call = reinterpret_cast<CuteQLegendMarkerPrivateCall7>(taken[7]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[8]) {
      int handled = 0;
      CuteQLegendMarkerPrivateCall8 call = reinterpret_cast<CuteQLegendMarkerPrivateCall8>(taken[8]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[9]) {
      int handled = 0;
      CuteQLegendMarkerPrivateCall9 call = reinterpret_cast<CuteQLegendMarkerPrivateCall9>(taken[9]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::disconnectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

  //  The extra method list of the class of Python this object is
  //  of: one for each class, made by ritual_cute_class_meta and
  //  handed over by ritual_cute_set_class_meta, with the function
  //  running its methods (cuteMetaInvoke of cute_slot_object). Qt
  //  asks 'metaObject()' for the list, as of every class moc
  //  wrote.
  const QMetaObject *cuteClassMeta = nullptr;
  int (*cuteMetaInvoke)(QObject *, const QMetaObject *, int,
                        void **) = nullptr;

  const QMetaObject *metaObject() const override {
    return cuteClassMeta ? cuteClassMeta : QLegendMarkerPrivate::metaObject();
  }

  //  Takes the extra method list (the index -0x43757465 is 'Cute'
  //  in ASCII) and its function, and hands that function each
  //  call of a method of the list by its number, with the list
  //  the method is in and its place there; every other call goes
  //  to Qt. The lists of the classes of Python a class is built
  //  on come before its own, as moc chains them. A list Python
  //  made has no 'static_metacall', where every one moc wrote has
  //  one: so no 'staticMetaObject' is named, which Qt does not
  //  offer for every class.
  int qt_metacall(QMetaObject::Call cuteKind, int cuteIndex,
                  void **cuteArguments) override {
    if (cuteKind == QMetaObject::CustomCall
        && cuteIndex == -0x43757465) {
      cuteClassMeta =
          static_cast<const QMetaObject *>(cuteArguments[0]);
      cuteMetaInvoke = reinterpret_cast<int (*)(
          QObject *, const QMetaObject *, int, void **)>(
          cuteArguments[1]);
      return 1;
    }
    if (cuteKind == QMetaObject::InvokeMetaMethod
        && cuteClassMeta && cuteMetaInvoke) {
      const QMetaObject *cuteOwner = cuteClassMeta;
      while (cuteOwner && cuteIndex < cuteOwner->methodOffset())
        cuteOwner = cuteOwner->superClass();
      if (cuteOwner && !cuteOwner->d.static_metacall)
        return cuteMetaInvoke(this, cuteOwner,
                              cuteIndex
                              - cuteOwner->methodOffset(),
                              cuteArguments);
    }
    return QLegendMarkerPrivate::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QLegendMarkerPrivate::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK20QLegendMarkerPrivate10metaObjectEv(
    const QLegendMarkerPrivate *self) {
  return self->metaObject();
}

//  void *QLegendMarkerPrivate::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN20QLegendMarkerPrivate11qt_metacastEPKc(
    QLegendMarkerPrivate *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QLegendMarkerPrivate::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN20QLegendMarkerPrivate11qt_metacallEN11QMetaObject4CallEiPPv(
    QLegendMarkerPrivate *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QLegendMarkerPrivate::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN20QLegendMarkerPrivate2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QLegendMarkerPrivate::tr(s, c, n));
}

//  QLegendMarkerPrivate::QLegendMarkerPrivate(QLegendMarker *q, QLegend
//      *legend)
extern "C" Q_DECL_EXPORT
QLegendMarkerPrivate *ritual_ZN20QLegendMarkerPrivateC1EP13QLegendMarkerP7QLegend(
    QLegendMarker *q,
    QLegend *legend) {
  return new CuteQLegendMarkerPrivate(q, legend);
}

//  QLegendMarkerPrivate::~QLegendMarkerPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QLegendMarkerPrivateD1Ev(QLegendMarkerPrivate *self) {
  delete self;
}

//  LegendMarkerItem *QLegendMarkerPrivate::item() const
extern "C" Q_DECL_EXPORT
LegendMarkerItem *ritual_ZNK20QLegendMarkerPrivate4itemEv(
    const QLegendMarkerPrivate *self) {
  return self->item();
}

//  QAbstractSeries *QLegendMarkerPrivate::series()
extern "C" Q_DECL_EXPORT
QAbstractSeries *ritual_ZN20QLegendMarkerPrivate6seriesEv(
    QLegendMarkerPrivate *self) {
  return self->series();
}

//  QObject *QLegendMarkerPrivate::relatedObject()
extern "C" Q_DECL_EXPORT
QObject *ritual_ZN20QLegendMarkerPrivate13relatedObjectEv(
    QLegendMarkerPrivate *self) {
  return self->relatedObject();
}

//  void QLegendMarkerPrivate::invalidateLegend()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QLegendMarkerPrivate16invalidateLegendEv(
    QLegendMarkerPrivate *self) {
  self->invalidateLegend();
}

//  void QLegendMarkerPrivate::invalidateAllItems()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QLegendMarkerPrivate18invalidateAllItemsEv(
    QLegendMarkerPrivate *self) {
  self->invalidateAllItems();
}

//  void QLegendMarkerPrivate::updated()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QLegendMarkerPrivate7updatedEv(QLegendMarkerPrivate *self) {
  self->updated();
}

//  void QLegendMarkerPrivate::handleShapeChange()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QLegendMarkerPrivate17handleShapeChangeEv(
    QLegendMarkerPrivate *self) {
  self->handleShapeChange();
}

//  QLegendMarker *QLegendMarkerPrivate::q_func()
extern "C" Q_DECL_EXPORT
QLegendMarker *ritual_ZN20QLegendMarkerPrivate6q_funcEv(
    QLegendMarkerPrivate *self) {
  return self->q_func();
}

//  const QLegendMarker *QLegendMarkerPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QLegendMarker *ritual_ZNK20QLegendMarkerPrivate6q_funcEv(
    const QLegendMarkerPrivate *self) {
  return self->q_func();
}

//  a Python function taken by a CuteQLegendMarkerPrivate, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QLegendMarkerPrivate(
    QLegendMarkerPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQLegendMarkerPrivate *>(self)->take(key, call);
}

//  the method list moc wrote for QLegendMarkerPrivate, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QLegendMarkerPrivate() {
  return &QLegendMarkerPrivate::staticMetaObject;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member LegendMarkerItem * QLegendMarkerPrivate::m_item
extern "C" Q_DECL_EXPORT
LegendMarkerItem *ritual_get_20QLegendMarkerPrivate6m_item(
    QLegendMarkerPrivate *self) {
  return self->m_item;
}

//  writes the data member LegendMarkerItem * QLegendMarkerPrivate::m_item
extern "C" Q_DECL_EXPORT
void ritual_set_20QLegendMarkerPrivate6m_item(
    QLegendMarkerPrivate *self,
    LegendMarkerItem *value) {
  self->m_item = value;
}

//  reads the data member QLegend * QLegendMarkerPrivate::m_legend
extern "C" Q_DECL_EXPORT
QLegend *ritual_get_20QLegendMarkerPrivate8m_legend(
    QLegendMarkerPrivate *self) {
  return self->m_legend;
}

//  writes the data member QLegend * QLegendMarkerPrivate::m_legend
extern "C" Q_DECL_EXPORT
void ritual_set_20QLegendMarkerPrivate8m_legend(
    QLegendMarkerPrivate *self,
    QLegend *value) {
  self->m_legend = value;
}

//  reads the data member bool QLegendMarkerPrivate::m_customLabel
extern "C" Q_DECL_EXPORT
bool ritual_get_20QLegendMarkerPrivate13m_customLabel(
    QLegendMarkerPrivate *self) {
  return self->m_customLabel;
}

//  writes the data member bool QLegendMarkerPrivate::m_customLabel
extern "C" Q_DECL_EXPORT
void ritual_set_20QLegendMarkerPrivate13m_customLabel(
    QLegendMarkerPrivate *self,
    bool value) {
  self->m_customLabel = value;
}

//  reads the data member bool QLegendMarkerPrivate::m_customBrush
extern "C" Q_DECL_EXPORT
bool ritual_get_20QLegendMarkerPrivate13m_customBrush(
    QLegendMarkerPrivate *self) {
  return self->m_customBrush;
}

//  writes the data member bool QLegendMarkerPrivate::m_customBrush
extern "C" Q_DECL_EXPORT
void ritual_set_20QLegendMarkerPrivate13m_customBrush(
    QLegendMarkerPrivate *self,
    bool value) {
  self->m_customBrush = value;
}

//  reads the data member bool QLegendMarkerPrivate::m_customPen
extern "C" Q_DECL_EXPORT
bool ritual_get_20QLegendMarkerPrivate11m_customPen(
    QLegendMarkerPrivate *self) {
  return self->m_customPen;
}

//  writes the data member bool QLegendMarkerPrivate::m_customPen
extern "C" Q_DECL_EXPORT
void ritual_set_20QLegendMarkerPrivate11m_customPen(
    QLegendMarkerPrivate *self,
    bool value) {
  self->m_customPen = value;
}

//  reads the data member QLegendMarker * QLegendMarkerPrivate::q_ptr
extern "C" Q_DECL_EXPORT
QLegendMarker *ritual_get_20QLegendMarkerPrivate5q_ptr(
    QLegendMarkerPrivate *self) {
  return self->q_ptr;
}

//  writes the data member QLegendMarker * QLegendMarkerPrivate::q_ptr
extern "C" Q_DECL_EXPORT
void ritual_set_20QLegendMarkerPrivate5q_ptr(
    QLegendMarkerPrivate *self,
    QLegendMarker *value) {
  self->q_ptr = value;
}
