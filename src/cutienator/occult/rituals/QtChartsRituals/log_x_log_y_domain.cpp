//  Written by dev_tooling.RitualGenerator from the records of
//  QtCharts/6.12.0/QtCharts/private/logxlogydomain_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCharts/6.12.0/QtCharts/private/qchartglobal_p.h>
#include <QtCharts/QtCharts>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCharts/6.12.0/QtCharts/private/logxlogydomain_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qrect.h>
#include <QtCore/qpoint.h>
#include <QtCore/qsize.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>

//  A LogXLogYDomain that Python can take functions over in. Every LogXLogYDomain
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef int (*CuteLogXLogYDomainCall0)(const void *, int *);
typedef void (*CuteLogXLogYDomainCall1)(const void *, qreal, qreal, qreal, qreal, int *);
typedef void (*CuteLogXLogYDomainCall2)(const void *, const QRectF *, int *);
typedef void (*CuteLogXLogYDomainCall3)(const void *, const QRectF *, int *);
typedef void (*CuteLogXLogYDomainCall4)(const void *, qreal, qreal, int *);
typedef const QPointF * (*CuteLogXLogYDomainCall5)(const void *, const QPointF *, bool *, int *);
typedef const QPointF * (*CuteLogXLogYDomainCall6)(const void *, const QPointF *, int *);
typedef const QList<QPointF> * (*CuteLogXLogYDomainCall7)(const void *, const QList<QPointF> *, int *);
typedef bool (*CuteLogXLogYDomainCall8)(const void *, QAbstractAxis *, int *);
typedef bool (*CuteLogXLogYDomainCall9)(const void *, QAbstractAxis *, int *);
typedef void (*CuteLogXLogYDomainCall10)(const void *, const QSizeF *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteLogXLogYDomainCall11)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteLogXLogYDomainCall12)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteLogXLogYDomainCall13)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteLogXLogYDomainCall14)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteLogXLogYDomainCall15)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteLogXLogYDomainCall16)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteLogXLogYDomainCall17)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteLogXLogYDomain : public LogXLogYDomain {
public:
  using LogXLogYDomain::LogXLogYDomain;
  void *taken[18] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN14AbstractDomain4typeEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14AbstractDomain8setRangeEdddd")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14AbstractDomain6zoomInERK6QRectF")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14AbstractDomain7zoomOutERK6QRectF")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14AbstractDomain4moveEdd")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK14AbstractDomain22calculateGeometryPointERK7QPointFRb")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK14AbstractDomain20calculateDomainPointERK7QPointF")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK14AbstractDomain23calculateGeometryPointsERK5QListI7QPointFE")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14AbstractDomain10attachAxisEP13QAbstractAxis")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14AbstractDomain10detachAxisEP13QAbstractAxis")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14AbstractDomain7setSizeERK6QSizeF")) {
      taken[10] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[11] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[12] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[13] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[14] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[15] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[16] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[17] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  DomainType LogXLogYDomain::type()
  AbstractDomain::DomainType type() override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteLogXLogYDomainCall0 cuteCall = reinterpret_cast<CuteLogXLogYDomainCall0>(taken[0]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<AbstractDomain::DomainType>(cuteGiven);
    }
    return LogXLogYDomain::type();
  }

  //  void LogXLogYDomain::setRange(qreal minX, qreal maxX, qreal minY,
  //      qreal maxY)
  void setRange(qreal minX, qreal maxX, qreal minY, qreal maxY) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteLogXLogYDomainCall1 cuteCall = reinterpret_cast<CuteLogXLogYDomainCall1>(taken[1]);
      cuteCall(this, minX, maxX, minY, maxY, &cuteHandled);
      if (cuteHandled) return;
    }
    LogXLogYDomain::setRange(minX, maxX, minY, maxY);
  }

  //  void LogXLogYDomain::zoomIn(const QRectF &rect)
  void zoomIn(const QRectF &rect) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteLogXLogYDomainCall2 cuteCall = reinterpret_cast<CuteLogXLogYDomainCall2>(taken[2]);
      cuteCall(this, &rect, &cuteHandled);
      if (cuteHandled) return;
    }
    LogXLogYDomain::zoomIn(rect);
  }

  //  void LogXLogYDomain::zoomOut(const QRectF &rect)
  void zoomOut(const QRectF &rect) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteLogXLogYDomainCall3 cuteCall = reinterpret_cast<CuteLogXLogYDomainCall3>(taken[3]);
      cuteCall(this, &rect, &cuteHandled);
      if (cuteHandled) return;
    }
    LogXLogYDomain::zoomOut(rect);
  }

  //  void LogXLogYDomain::move(qreal dx, qreal dy)
  void move(qreal dx, qreal dy) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteLogXLogYDomainCall4 cuteCall = reinterpret_cast<CuteLogXLogYDomainCall4>(taken[4]);
      cuteCall(this, dx, dy, &cuteHandled);
      if (cuteHandled) return;
    }
    LogXLogYDomain::move(dx, dy);
  }

  //  QPointF LogXLogYDomain::calculateGeometryPoint(const QPointF &point,
  //      bool &ok) const
  QPointF calculateGeometryPoint(
      const QPointF &point,
      bool &ok) const override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteLogXLogYDomainCall5 cuteCall = reinterpret_cast<CuteLogXLogYDomainCall5>(taken[5]);
      const QPointF * cuteGiven = cuteCall(this, &point, &ok, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return LogXLogYDomain::calculateGeometryPoint(point, ok);
  }

  //  QPointF LogXLogYDomain::calculateDomainPoint(const QPointF &point)
  //      const
  QPointF calculateDomainPoint(const QPointF &point) const override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteLogXLogYDomainCall6 cuteCall = reinterpret_cast<CuteLogXLogYDomainCall6>(taken[6]);
      const QPointF * cuteGiven = cuteCall(this, &point, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return LogXLogYDomain::calculateDomainPoint(point);
  }

  //  QList<QPointF> LogXLogYDomain::calculateGeometryPoints(const
  //      QList<QPointF> &list) const
  QList<QPointF> calculateGeometryPoints(
      const QList<QPointF> &list) const override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteLogXLogYDomainCall7 cuteCall = reinterpret_cast<CuteLogXLogYDomainCall7>(taken[7]);
      const QList<QPointF> * cuteGiven = cuteCall(this, &list, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return LogXLogYDomain::calculateGeometryPoints(list);
  }

  //  bool LogXLogYDomain::attachAxis(QAbstractAxis *axis)
  bool attachAxis(QAbstractAxis *axis) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteLogXLogYDomainCall8 cuteCall = reinterpret_cast<CuteLogXLogYDomainCall8>(taken[8]);
      bool cuteGiven = cuteCall(this, axis, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return LogXLogYDomain::attachAxis(axis);
  }

  //  bool LogXLogYDomain::detachAxis(QAbstractAxis *axis)
  bool detachAxis(QAbstractAxis *axis) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteLogXLogYDomainCall9 cuteCall = reinterpret_cast<CuteLogXLogYDomainCall9>(taken[9]);
      bool cuteGiven = cuteCall(this, axis, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return LogXLogYDomain::detachAxis(axis);
  }

  //  void AbstractDomain::setSize(const QSizeF &size)
  void setSize(const QSizeF &size) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteLogXLogYDomainCall10 cuteCall = reinterpret_cast<CuteLogXLogYDomainCall10>(taken[10]);
      cuteCall(this, &size, &cuteHandled);
      if (cuteHandled) return;
    }
    AbstractDomain::setSize(size);
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteLogXLogYDomainCall11 cuteCall = reinterpret_cast<CuteLogXLogYDomainCall11>(taken[11]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteLogXLogYDomainCall12 cuteCall = reinterpret_cast<CuteLogXLogYDomainCall12>(taken[12]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteLogXLogYDomainCall13 cuteCall = reinterpret_cast<CuteLogXLogYDomainCall13>(taken[13]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteLogXLogYDomainCall14 cuteCall = reinterpret_cast<CuteLogXLogYDomainCall14>(taken[14]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteLogXLogYDomainCall15 cuteCall = reinterpret_cast<CuteLogXLogYDomainCall15>(taken[15]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteLogXLogYDomainCall16 cuteCall = reinterpret_cast<CuteLogXLogYDomainCall16>(taken[16]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteLogXLogYDomainCall17 cuteCall = reinterpret_cast<CuteLogXLogYDomainCall17>(taken[17]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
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
    return cuteClassMeta ? cuteClassMeta : LogXLogYDomain::metaObject();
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
    return LogXLogYDomain::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *LogXLogYDomain::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK14LogXLogYDomain10metaObjectEv(
    const LogXLogYDomain *self) {
  return self->metaObject();
}

//  void *LogXLogYDomain::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN14LogXLogYDomain11qt_metacastEPKc(
    LogXLogYDomain *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int LogXLogYDomain::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN14LogXLogYDomain11qt_metacallEN11QMetaObject4CallEiPPv(
    LogXLogYDomain *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString LogXLogYDomain::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN14LogXLogYDomain2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(LogXLogYDomain::tr(s, c, n));
}

//  LogXLogYDomain::LogXLogYDomain(QObject *object)
extern "C" Q_DECL_EXPORT
LogXLogYDomain *ritual_ZN14LogXLogYDomainC1EP7QObject(QObject *object) {
  return new CuteLogXLogYDomain(object);
}

//  LogXLogYDomain::~LogXLogYDomain()
extern "C" Q_DECL_EXPORT
void ritual_ZN14LogXLogYDomainD1Ev(LogXLogYDomain *self) {
  delete self;
}

//  DomainType LogXLogYDomain::type()
extern "C" Q_DECL_EXPORT
AbstractDomain::DomainType ritual_ZN14LogXLogYDomain4typeEv(
    LogXLogYDomain *self) {
  return self->type();
}

//  void LogXLogYDomain::setRange(qreal minX, qreal maxX, qreal minY, qreal
//      maxY)
extern "C" Q_DECL_EXPORT
void ritual_ZN14LogXLogYDomain8setRangeEdddd(
    LogXLogYDomain *self,
    qreal minX,
    qreal maxX,
    qreal minY,
    qreal maxY) {
  self->setRange(minX, maxX, minY, maxY);
}

//  void LogXLogYDomain::zoomIn(const QRectF &rect)
extern "C" Q_DECL_EXPORT
void ritual_ZN14LogXLogYDomain6zoomInERK6QRectF(
    LogXLogYDomain *self,
    const QRectF *rect) {
  self->zoomIn(*rect);
}

//  void LogXLogYDomain::zoomOut(const QRectF &rect)
extern "C" Q_DECL_EXPORT
void ritual_ZN14LogXLogYDomain7zoomOutERK6QRectF(
    LogXLogYDomain *self,
    const QRectF *rect) {
  self->zoomOut(*rect);
}

//  void LogXLogYDomain::move(qreal dx, qreal dy)
extern "C" Q_DECL_EXPORT
void ritual_ZN14LogXLogYDomain4moveEdd(
    LogXLogYDomain *self,
    qreal dx,
    qreal dy) {
  self->move(dx, dy);
}

//  QPointF LogXLogYDomain::calculateGeometryPoint(const QPointF &point, bool
//      &ok) const
extern "C" Q_DECL_EXPORT
QPointF *ritual_ZNK14LogXLogYDomain22calculateGeometryPointERK7QPointFRb(
    const LogXLogYDomain *self,
    const QPointF *point,
    bool *ok) {
  return new QPointF(self->calculateGeometryPoint(*point, *ok));
}

//  QPointF LogXLogYDomain::calculateDomainPoint(const QPointF &point) const
extern "C" Q_DECL_EXPORT
QPointF *ritual_ZNK14LogXLogYDomain20calculateDomainPointERK7QPointF(
    const LogXLogYDomain *self,
    const QPointF *point) {
  return new QPointF(self->calculateDomainPoint(*point));
}

//  QList<QPointF> LogXLogYDomain::calculateGeometryPoints(const
//      QList<QPointF> &list) const
extern "C" Q_DECL_EXPORT
QList<QPointF> *ritual_ZNK14LogXLogYDomain23calculateGeometryPointsERK5QListI7QPointFE(
    const LogXLogYDomain *self,
    const QList<QPointF> *list) {
  return new QList<QPointF>(self->calculateGeometryPoints(*list));
}

//  bool LogXLogYDomain::attachAxis(QAbstractAxis *axis)
extern "C" Q_DECL_EXPORT
bool ritual_ZN14LogXLogYDomain10attachAxisEP13QAbstractAxis(
    LogXLogYDomain *self,
    QAbstractAxis *axis) {
  return self->attachAxis(axis);
}

//  bool LogXLogYDomain::detachAxis(QAbstractAxis *axis)
extern "C" Q_DECL_EXPORT
bool ritual_ZN14LogXLogYDomain10detachAxisEP13QAbstractAxis(
    LogXLogYDomain *self,
    QAbstractAxis *axis) {
  return self->detachAxis(axis);
}

//  void LogXLogYDomain::handleVerticalAxisBaseChanged(qreal baseY)
extern "C" Q_DECL_EXPORT
void ritual_ZN14LogXLogYDomain29handleVerticalAxisBaseChangedEd(
    LogXLogYDomain *self,
    qreal baseY) {
  self->handleVerticalAxisBaseChanged(baseY);
}

//  void LogXLogYDomain::handleHorizontalAxisBaseChanged(qreal baseX)
extern "C" Q_DECL_EXPORT
void ritual_ZN14LogXLogYDomain31handleHorizontalAxisBaseChangedEd(
    LogXLogYDomain *self,
    qreal baseX) {
  self->handleHorizontalAxisBaseChanged(baseX);
}

//  a Python function taken by a CuteLogXLogYDomain, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_LogXLogYDomain(
    LogXLogYDomain *self,
    const char *key,
    void *call) {
  return static_cast<CuteLogXLogYDomain *>(self)->take(key, call);
}

//  the method list moc wrote for LogXLogYDomain, for the extra method lists
//      of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_LogXLogYDomain() {
  return &LogXLogYDomain::staticMetaObject;
}

//  DomainType LogXLogYDomain::type()
extern "C" Q_DECL_EXPORT
AbstractDomain::DomainType ritual_own_ZN14LogXLogYDomain4typeEv(
    LogXLogYDomain *self) {
  return self->LogXLogYDomain::type();
}

//  void LogXLogYDomain::setRange(qreal minX, qreal maxX, qreal minY, qreal
//      maxY)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN14LogXLogYDomain8setRangeEdddd(
    LogXLogYDomain *self,
    qreal minX,
    qreal maxX,
    qreal minY,
    qreal maxY) {
  self->LogXLogYDomain::setRange(minX, maxX, minY, maxY);
}

//  void LogXLogYDomain::zoomIn(const QRectF &rect)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN14LogXLogYDomain6zoomInERK6QRectF(
    LogXLogYDomain *self,
    const QRectF *rect) {
  self->LogXLogYDomain::zoomIn(*rect);
}

//  void LogXLogYDomain::zoomOut(const QRectF &rect)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN14LogXLogYDomain7zoomOutERK6QRectF(
    LogXLogYDomain *self,
    const QRectF *rect) {
  self->LogXLogYDomain::zoomOut(*rect);
}

//  void LogXLogYDomain::move(qreal dx, qreal dy)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN14LogXLogYDomain4moveEdd(
    LogXLogYDomain *self,
    qreal dx,
    qreal dy) {
  self->LogXLogYDomain::move(dx, dy);
}

//  QPointF LogXLogYDomain::calculateDomainPoint(const QPointF &point) const
extern "C" Q_DECL_EXPORT
QPointF *ritual_own_ZNK14LogXLogYDomain20calculateDomainPointERK7QPointF(
    const LogXLogYDomain *self,
    const QPointF *point) {
  return new QPointF(self->LogXLogYDomain::calculateDomainPoint(*point));
}

//  bool LogXLogYDomain::attachAxis(QAbstractAxis *axis)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN14LogXLogYDomain10attachAxisEP13QAbstractAxis(
    LogXLogYDomain *self,
    QAbstractAxis *axis) {
  return self->LogXLogYDomain::attachAxis(axis);
}

//  bool LogXLogYDomain::detachAxis(QAbstractAxis *axis)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN14LogXLogYDomain10detachAxisEP13QAbstractAxis(
    LogXLogYDomain *self,
    QAbstractAxis *axis) {
  return self->LogXLogYDomain::detachAxis(axis);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member qreal LogXLogYDomain::m_logLeftX
extern "C" Q_DECL_EXPORT
qreal ritual_get_14LogXLogYDomain10m_logLeftX(LogXLogYDomain *self) {
  return self->m_logLeftX;
}

//  writes the data member qreal LogXLogYDomain::m_logLeftX
extern "C" Q_DECL_EXPORT
void ritual_set_14LogXLogYDomain10m_logLeftX(
    LogXLogYDomain *self,
    qreal value) {
  self->m_logLeftX = value;
}

//  reads the data member qreal LogXLogYDomain::m_logRightX
extern "C" Q_DECL_EXPORT
qreal ritual_get_14LogXLogYDomain11m_logRightX(LogXLogYDomain *self) {
  return self->m_logRightX;
}

//  writes the data member qreal LogXLogYDomain::m_logRightX
extern "C" Q_DECL_EXPORT
void ritual_set_14LogXLogYDomain11m_logRightX(
    LogXLogYDomain *self,
    qreal value) {
  self->m_logRightX = value;
}

//  reads the data member qreal LogXLogYDomain::m_logBaseX
extern "C" Q_DECL_EXPORT
qreal ritual_get_14LogXLogYDomain10m_logBaseX(LogXLogYDomain *self) {
  return self->m_logBaseX;
}

//  writes the data member qreal LogXLogYDomain::m_logBaseX
extern "C" Q_DECL_EXPORT
void ritual_set_14LogXLogYDomain10m_logBaseX(
    LogXLogYDomain *self,
    qreal value) {
  self->m_logBaseX = value;
}

//  reads the data member qreal LogXLogYDomain::m_logLeftY
extern "C" Q_DECL_EXPORT
qreal ritual_get_14LogXLogYDomain10m_logLeftY(LogXLogYDomain *self) {
  return self->m_logLeftY;
}

//  writes the data member qreal LogXLogYDomain::m_logLeftY
extern "C" Q_DECL_EXPORT
void ritual_set_14LogXLogYDomain10m_logLeftY(
    LogXLogYDomain *self,
    qreal value) {
  self->m_logLeftY = value;
}

//  reads the data member qreal LogXLogYDomain::m_logRightY
extern "C" Q_DECL_EXPORT
qreal ritual_get_14LogXLogYDomain11m_logRightY(LogXLogYDomain *self) {
  return self->m_logRightY;
}

//  writes the data member qreal LogXLogYDomain::m_logRightY
extern "C" Q_DECL_EXPORT
void ritual_set_14LogXLogYDomain11m_logRightY(
    LogXLogYDomain *self,
    qreal value) {
  self->m_logRightY = value;
}

//  reads the data member qreal LogXLogYDomain::m_logBaseY
extern "C" Q_DECL_EXPORT
qreal ritual_get_14LogXLogYDomain10m_logBaseY(LogXLogYDomain *self) {
  return self->m_logBaseY;
}

//  writes the data member qreal LogXLogYDomain::m_logBaseY
extern "C" Q_DECL_EXPORT
void ritual_set_14LogXLogYDomain10m_logBaseY(
    LogXLogYDomain *self,
    qreal value) {
  self->m_logBaseY = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QPointF LogXLogYDomain::calculateGeometryPoint(const QPointF &point, bool
//      &ok) const
extern "C" Q_DECL_EXPORT
QPointF *ritual_own_ZNK14LogXLogYDomain22calculateGeometryPointERK7QPointFRb(
    const LogXLogYDomain *self,
    const QPointF *point,
    bool *ok) {
  return new QPointF(
      self->LogXLogYDomain::calculateGeometryPoint(
          *point,
          *ok));
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QList<QPointF> LogXLogYDomain::calculateGeometryPoints(const
//      QList<QPointF> &list) const
extern "C" Q_DECL_EXPORT
QList<QPointF> *ritual_own_ZNK14LogXLogYDomain23calculateGeometryPointsERK5QListI7QPointFE(
    const LogXLogYDomain *self,
    const QList<QPointF> *list) {
  return new QList<QPointF>(
      self->LogXLogYDomain::calculateGeometryPoints(
          *list));
}
