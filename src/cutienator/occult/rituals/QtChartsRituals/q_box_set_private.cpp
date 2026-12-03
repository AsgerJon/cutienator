//  Written by dev_tooling.RitualGenerator from the records of
//  QtCharts/6.12.0/QtCharts/private/qboxset_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtCharts/qchartglobal.h>
#include <QtCharts/6.12.0/QtCharts/private/qchartglobal_p.h>
#if QT_CONFIG(charts_boxplot_chart)
#include <QtCharts/6.12.0/QtCharts/private/qchartglobal_p.h>
#include <QtCharts/QtCharts>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCharts/6.12.0/QtCharts/private/qboxset_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QBoxSetPrivate that Python can take functions over in. Every QBoxSetPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQBoxSetPrivateCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQBoxSetPrivateCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQBoxSetPrivateCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQBoxSetPrivateCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQBoxSetPrivateCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQBoxSetPrivateCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQBoxSetPrivateCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQBoxSetPrivate : public QBoxSetPrivate {
public:
  using QBoxSetPrivate::QBoxSetPrivate;
  void *taken[7] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[1] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[2] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[0]) {
      int handled = 0;
      CuteQBoxSetPrivateCall0 call = reinterpret_cast<CuteQBoxSetPrivateCall0>(taken[0]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[1]) {
      int handled = 0;
      CuteQBoxSetPrivateCall1 call = reinterpret_cast<CuteQBoxSetPrivateCall1>(taken[1]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[2]) {
      int handled = 0;
      CuteQBoxSetPrivateCall2 call = reinterpret_cast<CuteQBoxSetPrivateCall2>(taken[2]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[3]) {
      int handled = 0;
      CuteQBoxSetPrivateCall3 call = reinterpret_cast<CuteQBoxSetPrivateCall3>(taken[3]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[4]) {
      int handled = 0;
      CuteQBoxSetPrivateCall4 call = reinterpret_cast<CuteQBoxSetPrivateCall4>(taken[4]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[5]) {
      int handled = 0;
      CuteQBoxSetPrivateCall5 call = reinterpret_cast<CuteQBoxSetPrivateCall5>(taken[5]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[6]) {
      int handled = 0;
      CuteQBoxSetPrivateCall6 call = reinterpret_cast<CuteQBoxSetPrivateCall6>(taken[6]);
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
    return cuteClassMeta ? cuteClassMeta : QBoxSetPrivate::metaObject();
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
    return QBoxSetPrivate::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QBoxSetPrivate::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK14QBoxSetPrivate10metaObjectEv(
    const QBoxSetPrivate *self) {
  return self->metaObject();
}

//  void *QBoxSetPrivate::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN14QBoxSetPrivate11qt_metacastEPKc(
    QBoxSetPrivate *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QBoxSetPrivate::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN14QBoxSetPrivate11qt_metacallEN11QMetaObject4CallEiPPv(
    QBoxSetPrivate *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QBoxSetPrivate::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN14QBoxSetPrivate2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QBoxSetPrivate::tr(s, c, n));
}

//  QBoxSetPrivate::QBoxSetPrivate(const QString label, QBoxSet *parent)
extern "C" Q_DECL_EXPORT
QBoxSetPrivate *ritual_ZN14QBoxSetPrivateC1E7QStringP7QBoxSet(
    const QString *label,
    QBoxSet *parent) {
  return new CuteQBoxSetPrivate(*label, parent);
}

//  QBoxSetPrivate::~QBoxSetPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QBoxSetPrivateD1Ev(QBoxSetPrivate *self) {
  delete self;
}

//  bool QBoxSetPrivate::append(qreal value)
extern "C" Q_DECL_EXPORT
bool ritual_ZN14QBoxSetPrivate6appendEd(QBoxSetPrivate *self, qreal value) {
  return self->append(value);
}

//  bool QBoxSetPrivate::append(const QList<qreal> &values)
extern "C" Q_DECL_EXPORT
bool ritual_ZN14QBoxSetPrivate6appendERK5QListIdE(
    QBoxSetPrivate *self,
    const QList<qreal> *values) {
  return self->append(*values);
}

//  void QBoxSetPrivate::clear()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QBoxSetPrivate5clearEv(QBoxSetPrivate *self) {
  self->clear();
}

//  void QBoxSetPrivate::setValue(const int index, const qreal value)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QBoxSetPrivate8setValueEid(
    QBoxSetPrivate *self,
    int index,
    qreal value) {
  self->setValue(index, value);
}

//  qreal QBoxSetPrivate::value(const int index)
extern "C" Q_DECL_EXPORT
qreal ritual_ZN14QBoxSetPrivate5valueEi(QBoxSetPrivate *self, int index) {
  return self->value(index);
}

//  void QBoxSetPrivate::restructuredBox()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QBoxSetPrivate15restructuredBoxEv(QBoxSetPrivate *self) {
  self->restructuredBox();
}

//  void QBoxSetPrivate::updatedBox()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QBoxSetPrivate10updatedBoxEv(QBoxSetPrivate *self) {
  self->updatedBox();
}

//  void QBoxSetPrivate::updatedLayout()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QBoxSetPrivate13updatedLayoutEv(QBoxSetPrivate *self) {
  self->updatedLayout();
}

//  a Python function taken by a CuteQBoxSetPrivate, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QBoxSetPrivate(
    QBoxSetPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQBoxSetPrivate *>(self)->take(key, call);
}

//  the method list moc wrote for QBoxSetPrivate, for the extra method lists
//      of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QBoxSetPrivate() {
  return &QBoxSetPrivate::staticMetaObject;
}

#endif  // QT_CONFIG(charts_boxplot_chart)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(charts_boxplot_chart)
#include <QtGui/qpen.h>
#include <QtGui/qbrush.h>
#include <QtGui/qfont.h>

//  reads the data member const QBoxSet * QBoxSetPrivate::q_ptr
extern "C" Q_DECL_EXPORT
const QBoxSet *ritual_get_14QBoxSetPrivate5q_ptr(QBoxSetPrivate *self) {
  return self->q_ptr;
}

//  writes the data member const QBoxSet * QBoxSetPrivate::q_ptr
extern "C" Q_DECL_EXPORT
void ritual_set_14QBoxSetPrivate5q_ptr(
    QBoxSetPrivate *self,
    const QBoxSet *value) {
  self->q_ptr = value;
}

//  reads the data member QString QBoxSetPrivate::m_label
extern "C" Q_DECL_EXPORT
QString *ritual_get_14QBoxSetPrivate7m_label(QBoxSetPrivate *self) {
  return new QString(self->m_label);
}

//  writes the data member QString QBoxSetPrivate::m_label
extern "C" Q_DECL_EXPORT
void ritual_set_14QBoxSetPrivate7m_label(
    QBoxSetPrivate *self,
    const QString *value) {
  self->m_label = *value;
}

//  reads the data member const int QBoxSetPrivate::m_valuesCount
extern "C" Q_DECL_EXPORT
int ritual_get_14QBoxSetPrivate13m_valuesCount(QBoxSetPrivate *self) {
  return self->m_valuesCount;
}

//  reads the data member int QBoxSetPrivate::m_appendCount
extern "C" Q_DECL_EXPORT
int ritual_get_14QBoxSetPrivate13m_appendCount(QBoxSetPrivate *self) {
  return self->m_appendCount;
}

//  writes the data member int QBoxSetPrivate::m_appendCount
extern "C" Q_DECL_EXPORT
void ritual_set_14QBoxSetPrivate13m_appendCount(
    QBoxSetPrivate *self,
    int value) {
  self->m_appendCount = value;
}

//  reads the data member QPen QBoxSetPrivate::m_pen
extern "C" Q_DECL_EXPORT
QPen *ritual_get_14QBoxSetPrivate5m_pen(QBoxSetPrivate *self) {
  return &self->m_pen;
}

//  writes the data member QPen QBoxSetPrivate::m_pen
extern "C" Q_DECL_EXPORT
void ritual_set_14QBoxSetPrivate5m_pen(
    QBoxSetPrivate *self,
    const QPen *value) {
  self->m_pen = *value;
}

//  reads the data member QBrush QBoxSetPrivate::m_brush
extern "C" Q_DECL_EXPORT
QBrush *ritual_get_14QBoxSetPrivate7m_brush(QBoxSetPrivate *self) {
  return &self->m_brush;
}

//  writes the data member QBrush QBoxSetPrivate::m_brush
extern "C" Q_DECL_EXPORT
void ritual_set_14QBoxSetPrivate7m_brush(
    QBoxSetPrivate *self,
    const QBrush *value) {
  self->m_brush = *value;
}

//  reads the data member QBrush QBoxSetPrivate::m_labelBrush
extern "C" Q_DECL_EXPORT
QBrush *ritual_get_14QBoxSetPrivate12m_labelBrush(QBoxSetPrivate *self) {
  return &self->m_labelBrush;
}

//  writes the data member QBrush QBoxSetPrivate::m_labelBrush
extern "C" Q_DECL_EXPORT
void ritual_set_14QBoxSetPrivate12m_labelBrush(
    QBoxSetPrivate *self,
    const QBrush *value) {
  self->m_labelBrush = *value;
}

//  reads the data member QFont QBoxSetPrivate::m_labelFont
extern "C" Q_DECL_EXPORT
QFont *ritual_get_14QBoxSetPrivate11m_labelFont(QBoxSetPrivate *self) {
  return &self->m_labelFont;
}

//  writes the data member QFont QBoxSetPrivate::m_labelFont
extern "C" Q_DECL_EXPORT
void ritual_set_14QBoxSetPrivate11m_labelFont(
    QBoxSetPrivate *self,
    const QFont *value) {
  self->m_labelFont = *value;
}

//  reads the data member QBoxPlotSeriesPrivate * QBoxSetPrivate::m_series
extern "C" Q_DECL_EXPORT
QBoxPlotSeriesPrivate *ritual_get_14QBoxSetPrivate8m_series(
    QBoxSetPrivate *self) {
  return self->m_series;
}

//  writes the data member QBoxPlotSeriesPrivate * QBoxSetPrivate::m_series
extern "C" Q_DECL_EXPORT
void ritual_set_14QBoxSetPrivate8m_series(
    QBoxSetPrivate *self,
    QBoxPlotSeriesPrivate *value) {
  self->m_series = value;
}

#endif  // QT_CONFIG(charts_boxplot_chart)
