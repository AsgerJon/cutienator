//  Written by dev_tooling.RitualGenerator from the records of
//  QtCharts/6.12.0/QtCharts/private/logxypolardomain_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCharts/6.12.0/QtCharts/private/qchartglobal_p.h>
#include <QtCharts/QtCharts>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCharts/6.12.0/QtCharts/private/logxypolardomain_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qrect.h>
#include <QtCore/qpoint.h>
#include <QtCore/qsize.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  Only a class built on LogXYPolarDomain may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnLogXYPolarDomain : LogXYPolarDomain {
  using LogXYPolarDomain::toAngularCoordinate;
  using LogXYPolarDomain::toRadialCoordinate;
};

//  A LogXYPolarDomain that Python can take functions over in. Every LogXYPolarDomain
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef int (*CuteLogXYPolarDomainCall0)(const void *, int *);
typedef void (*CuteLogXYPolarDomainCall1)(const void *, qreal, qreal, qreal, qreal, int *);
typedef void (*CuteLogXYPolarDomainCall2)(const void *, const QRectF *, int *);
typedef void (*CuteLogXYPolarDomainCall3)(const void *, const QRectF *, int *);
typedef void (*CuteLogXYPolarDomainCall4)(const void *, qreal, qreal, int *);
typedef const QPointF * (*CuteLogXYPolarDomainCall5)(const void *, const QPointF *, int *);
typedef bool (*CuteLogXYPolarDomainCall6)(const void *, QAbstractAxis *, int *);
typedef bool (*CuteLogXYPolarDomainCall7)(const void *, QAbstractAxis *, int *);
typedef qreal (*CuteLogXYPolarDomainCall8)(const void *, qreal, bool *, int *);
typedef qreal (*CuteLogXYPolarDomainCall9)(const void *, qreal, bool *, int *);
typedef void (*CuteLogXYPolarDomainCall10)(const void *, const QSizeF *, int *);
typedef const QPointF * (*CuteLogXYPolarDomainCall11)(const void *, const QPointF *, bool *, int *);
typedef const QList<QPointF> * (*CuteLogXYPolarDomainCall12)(const void *, const QList<QPointF> *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteLogXYPolarDomainCall13)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteLogXYPolarDomainCall14)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteLogXYPolarDomainCall15)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteLogXYPolarDomainCall16)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteLogXYPolarDomainCall17)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteLogXYPolarDomainCall18)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteLogXYPolarDomainCall19)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteLogXYPolarDomain : public LogXYPolarDomain {
public:
  using LogXYPolarDomain::LogXYPolarDomain;
  void *taken[20] = {};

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
    if (!std::strcmp(key, "_ZNK14AbstractDomain20calculateDomainPointERK7QPointF")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14AbstractDomain10attachAxisEP13QAbstractAxis")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14AbstractDomain10detachAxisEP13QAbstractAxis")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11PolarDomain19toAngularCoordinateEdRb")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11PolarDomain18toRadialCoordinateEdRb")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14AbstractDomain7setSizeERK6QSizeF")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK14AbstractDomain22calculateGeometryPointERK7QPointFRb")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK14AbstractDomain23calculateGeometryPointsERK5QListI7QPointFE")) {
      taken[12] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[13] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[14] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[15] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[16] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[17] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[18] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[19] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  DomainType LogXYPolarDomain::type()
  AbstractDomain::DomainType type() override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteLogXYPolarDomainCall0 cuteCall = reinterpret_cast<CuteLogXYPolarDomainCall0>(taken[0]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<AbstractDomain::DomainType>(cuteGiven);
    }
    return LogXYPolarDomain::type();
  }

  //  void LogXYPolarDomain::setRange(qreal minX, qreal maxX, qreal minY,
  //      qreal maxY)
  void setRange(qreal minX, qreal maxX, qreal minY, qreal maxY) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteLogXYPolarDomainCall1 cuteCall = reinterpret_cast<CuteLogXYPolarDomainCall1>(taken[1]);
      cuteCall(this, minX, maxX, minY, maxY, &cuteHandled);
      if (cuteHandled) return;
    }
    LogXYPolarDomain::setRange(minX, maxX, minY, maxY);
  }

  //  void LogXYPolarDomain::zoomIn(const QRectF &rect)
  void zoomIn(const QRectF &rect) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteLogXYPolarDomainCall2 cuteCall = reinterpret_cast<CuteLogXYPolarDomainCall2>(taken[2]);
      cuteCall(this, &rect, &cuteHandled);
      if (cuteHandled) return;
    }
    LogXYPolarDomain::zoomIn(rect);
  }

  //  void LogXYPolarDomain::zoomOut(const QRectF &rect)
  void zoomOut(const QRectF &rect) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteLogXYPolarDomainCall3 cuteCall = reinterpret_cast<CuteLogXYPolarDomainCall3>(taken[3]);
      cuteCall(this, &rect, &cuteHandled);
      if (cuteHandled) return;
    }
    LogXYPolarDomain::zoomOut(rect);
  }

  //  void LogXYPolarDomain::move(qreal dx, qreal dy)
  void move(qreal dx, qreal dy) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteLogXYPolarDomainCall4 cuteCall = reinterpret_cast<CuteLogXYPolarDomainCall4>(taken[4]);
      cuteCall(this, dx, dy, &cuteHandled);
      if (cuteHandled) return;
    }
    LogXYPolarDomain::move(dx, dy);
  }

  //  QPointF LogXYPolarDomain::calculateDomainPoint(const QPointF &point)
  //      const
  QPointF calculateDomainPoint(const QPointF &point) const override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteLogXYPolarDomainCall5 cuteCall = reinterpret_cast<CuteLogXYPolarDomainCall5>(taken[5]);
      const QPointF * cuteGiven = cuteCall(this, &point, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return LogXYPolarDomain::calculateDomainPoint(point);
  }

  //  bool LogXYPolarDomain::attachAxis(QAbstractAxis *axis)
  bool attachAxis(QAbstractAxis *axis) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteLogXYPolarDomainCall6 cuteCall = reinterpret_cast<CuteLogXYPolarDomainCall6>(taken[6]);
      bool cuteGiven = cuteCall(this, axis, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return LogXYPolarDomain::attachAxis(axis);
  }

  //  bool LogXYPolarDomain::detachAxis(QAbstractAxis *axis)
  bool detachAxis(QAbstractAxis *axis) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteLogXYPolarDomainCall7 cuteCall = reinterpret_cast<CuteLogXYPolarDomainCall7>(taken[7]);
      bool cuteGiven = cuteCall(this, axis, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return LogXYPolarDomain::detachAxis(axis);
  }

  //  qreal LogXYPolarDomain::toAngularCoordinate(qreal value, bool &ok)
  //      const
  qreal toAngularCoordinate(qreal value, bool &ok) const override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteLogXYPolarDomainCall8 cuteCall = reinterpret_cast<CuteLogXYPolarDomainCall8>(taken[8]);
      qreal cuteGiven = cuteCall(this, value, &ok, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return LogXYPolarDomain::toAngularCoordinate(value, ok);
  }

  //  qreal LogXYPolarDomain::toRadialCoordinate(qreal value, bool &ok)
  //      const
  qreal toRadialCoordinate(qreal value, bool &ok) const override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteLogXYPolarDomainCall9 cuteCall = reinterpret_cast<CuteLogXYPolarDomainCall9>(taken[9]);
      qreal cuteGiven = cuteCall(this, value, &ok, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return LogXYPolarDomain::toRadialCoordinate(value, ok);
  }

  //  void PolarDomain::setSize(const QSizeF &size)
  void setSize(const QSizeF &size) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteLogXYPolarDomainCall10 cuteCall = reinterpret_cast<CuteLogXYPolarDomainCall10>(taken[10]);
      cuteCall(this, &size, &cuteHandled);
      if (cuteHandled) return;
    }
    PolarDomain::setSize(size);
  }

  //  QPointF PolarDomain::calculateGeometryPoint(const QPointF &point,
  //      bool &ok) const
  QPointF calculateGeometryPoint(
      const QPointF &point,
      bool &ok) const override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteLogXYPolarDomainCall11 cuteCall = reinterpret_cast<CuteLogXYPolarDomainCall11>(taken[11]);
      const QPointF * cuteGiven = cuteCall(this, &point, &ok, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return PolarDomain::calculateGeometryPoint(point, ok);
  }

  //  QList<QPointF> PolarDomain::calculateGeometryPoints(const
  //      QList<QPointF> &list) const
  QList<QPointF> calculateGeometryPoints(
      const QList<QPointF> &list) const override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteLogXYPolarDomainCall12 cuteCall = reinterpret_cast<CuteLogXYPolarDomainCall12>(taken[12]);
      const QList<QPointF> * cuteGiven = cuteCall(this, &list, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return PolarDomain::calculateGeometryPoints(list);
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteLogXYPolarDomainCall13 cuteCall = reinterpret_cast<CuteLogXYPolarDomainCall13>(taken[13]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteLogXYPolarDomainCall14 cuteCall = reinterpret_cast<CuteLogXYPolarDomainCall14>(taken[14]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteLogXYPolarDomainCall15 cuteCall = reinterpret_cast<CuteLogXYPolarDomainCall15>(taken[15]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteLogXYPolarDomainCall16 cuteCall = reinterpret_cast<CuteLogXYPolarDomainCall16>(taken[16]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteLogXYPolarDomainCall17 cuteCall = reinterpret_cast<CuteLogXYPolarDomainCall17>(taken[17]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteLogXYPolarDomainCall18 cuteCall = reinterpret_cast<CuteLogXYPolarDomainCall18>(taken[18]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteLogXYPolarDomainCall19 cuteCall = reinterpret_cast<CuteLogXYPolarDomainCall19>(taken[19]);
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
    return cuteClassMeta ? cuteClassMeta : LogXYPolarDomain::metaObject();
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
    return LogXYPolarDomain::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *LogXYPolarDomain::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK16LogXYPolarDomain10metaObjectEv(
    const LogXYPolarDomain *self) {
  return self->metaObject();
}

//  void *LogXYPolarDomain::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN16LogXYPolarDomain11qt_metacastEPKc(
    LogXYPolarDomain *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int LogXYPolarDomain::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN16LogXYPolarDomain11qt_metacallEN11QMetaObject4CallEiPPv(
    LogXYPolarDomain *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString LogXYPolarDomain::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN16LogXYPolarDomain2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(LogXYPolarDomain::tr(s, c, n));
}

//  LogXYPolarDomain::LogXYPolarDomain(QObject *object)
extern "C" Q_DECL_EXPORT
LogXYPolarDomain *ritual_ZN16LogXYPolarDomainC1EP7QObject(QObject *object) {
  return new CuteLogXYPolarDomain(object);
}

//  LogXYPolarDomain::~LogXYPolarDomain()
extern "C" Q_DECL_EXPORT
void ritual_ZN16LogXYPolarDomainD1Ev(LogXYPolarDomain *self) {
  delete self;
}

//  DomainType LogXYPolarDomain::type()
extern "C" Q_DECL_EXPORT
AbstractDomain::DomainType ritual_ZN16LogXYPolarDomain4typeEv(
    LogXYPolarDomain *self) {
  return self->type();
}

//  void LogXYPolarDomain::setRange(qreal minX, qreal maxX, qreal minY, qreal
//      maxY)
extern "C" Q_DECL_EXPORT
void ritual_ZN16LogXYPolarDomain8setRangeEdddd(
    LogXYPolarDomain *self,
    qreal minX,
    qreal maxX,
    qreal minY,
    qreal maxY) {
  self->setRange(minX, maxX, minY, maxY);
}

//  void LogXYPolarDomain::zoomIn(const QRectF &rect)
extern "C" Q_DECL_EXPORT
void ritual_ZN16LogXYPolarDomain6zoomInERK6QRectF(
    LogXYPolarDomain *self,
    const QRectF *rect) {
  self->zoomIn(*rect);
}

//  void LogXYPolarDomain::zoomOut(const QRectF &rect)
extern "C" Q_DECL_EXPORT
void ritual_ZN16LogXYPolarDomain7zoomOutERK6QRectF(
    LogXYPolarDomain *self,
    const QRectF *rect) {
  self->zoomOut(*rect);
}

//  void LogXYPolarDomain::move(qreal dx, qreal dy)
extern "C" Q_DECL_EXPORT
void ritual_ZN16LogXYPolarDomain4moveEdd(
    LogXYPolarDomain *self,
    qreal dx,
    qreal dy) {
  self->move(dx, dy);
}

//  QPointF LogXYPolarDomain::calculateDomainPoint(const QPointF &point)
//      const
extern "C" Q_DECL_EXPORT
QPointF *ritual_ZNK16LogXYPolarDomain20calculateDomainPointERK7QPointF(
    const LogXYPolarDomain *self,
    const QPointF *point) {
  return new QPointF(self->calculateDomainPoint(*point));
}

//  bool LogXYPolarDomain::attachAxis(QAbstractAxis *axis)
extern "C" Q_DECL_EXPORT
bool ritual_ZN16LogXYPolarDomain10attachAxisEP13QAbstractAxis(
    LogXYPolarDomain *self,
    QAbstractAxis *axis) {
  return self->attachAxis(axis);
}

//  bool LogXYPolarDomain::detachAxis(QAbstractAxis *axis)
extern "C" Q_DECL_EXPORT
bool ritual_ZN16LogXYPolarDomain10detachAxisEP13QAbstractAxis(
    LogXYPolarDomain *self,
    QAbstractAxis *axis) {
  return self->detachAxis(axis);
}

//  void LogXYPolarDomain::handleHorizontalAxisBaseChanged(qreal baseX)
extern "C" Q_DECL_EXPORT
void ritual_ZN16LogXYPolarDomain31handleHorizontalAxisBaseChangedEd(
    LogXYPolarDomain *self,
    qreal baseX) {
  self->handleHorizontalAxisBaseChanged(baseX);
}

//  qreal LogXYPolarDomain::toAngularCoordinate(qreal value, bool &ok) const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK16LogXYPolarDomain19toAngularCoordinateEdRb(
    const LogXYPolarDomain *self,
    qreal value,
    bool *ok) {
  return self->toAngularCoordinate(value, *ok);
}

//  qreal LogXYPolarDomain::toRadialCoordinate(qreal value, bool &ok) const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK16LogXYPolarDomain18toRadialCoordinateEdRb(
    const LogXYPolarDomain *self,
    qreal value,
    bool *ok) {
  return self->toRadialCoordinate(value, *ok);
}

//  a Python function taken by a CuteLogXYPolarDomain, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_LogXYPolarDomain(
    LogXYPolarDomain *self,
    const char *key,
    void *call) {
  return static_cast<CuteLogXYPolarDomain *>(self)->take(key, call);
}

//  the method list moc wrote for LogXYPolarDomain, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_LogXYPolarDomain() {
  return &LogXYPolarDomain::staticMetaObject;
}

//  DomainType LogXYPolarDomain::type()
extern "C" Q_DECL_EXPORT
AbstractDomain::DomainType ritual_own_ZN16LogXYPolarDomain4typeEv(
    LogXYPolarDomain *self) {
  return self->LogXYPolarDomain::type();
}

//  void LogXYPolarDomain::setRange(qreal minX, qreal maxX, qreal minY, qreal
//      maxY)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN16LogXYPolarDomain8setRangeEdddd(
    LogXYPolarDomain *self,
    qreal minX,
    qreal maxX,
    qreal minY,
    qreal maxY) {
  self->LogXYPolarDomain::setRange(minX, maxX, minY, maxY);
}

//  void LogXYPolarDomain::zoomIn(const QRectF &rect)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN16LogXYPolarDomain6zoomInERK6QRectF(
    LogXYPolarDomain *self,
    const QRectF *rect) {
  self->LogXYPolarDomain::zoomIn(*rect);
}

//  void LogXYPolarDomain::zoomOut(const QRectF &rect)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN16LogXYPolarDomain7zoomOutERK6QRectF(
    LogXYPolarDomain *self,
    const QRectF *rect) {
  self->LogXYPolarDomain::zoomOut(*rect);
}

//  void LogXYPolarDomain::move(qreal dx, qreal dy)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN16LogXYPolarDomain4moveEdd(
    LogXYPolarDomain *self,
    qreal dx,
    qreal dy) {
  self->LogXYPolarDomain::move(dx, dy);
}

//  QPointF LogXYPolarDomain::calculateDomainPoint(const QPointF &point)
//      const
extern "C" Q_DECL_EXPORT
QPointF *ritual_own_ZNK16LogXYPolarDomain20calculateDomainPointERK7QPointF(
    const LogXYPolarDomain *self,
    const QPointF *point) {
  return new QPointF(self->LogXYPolarDomain::calculateDomainPoint(*point));
}

//  bool LogXYPolarDomain::attachAxis(QAbstractAxis *axis)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN16LogXYPolarDomain10attachAxisEP13QAbstractAxis(
    LogXYPolarDomain *self,
    QAbstractAxis *axis) {
  return self->LogXYPolarDomain::attachAxis(axis);
}

//  bool LogXYPolarDomain::detachAxis(QAbstractAxis *axis)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN16LogXYPolarDomain10detachAxisEP13QAbstractAxis(
    LogXYPolarDomain *self,
    QAbstractAxis *axis) {
  return self->LogXYPolarDomain::detachAxis(axis);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member qreal LogXYPolarDomain::m_logLeftX
extern "C" Q_DECL_EXPORT
qreal ritual_get_16LogXYPolarDomain10m_logLeftX(LogXYPolarDomain *self) {
  return self->m_logLeftX;
}

//  writes the data member qreal LogXYPolarDomain::m_logLeftX
extern "C" Q_DECL_EXPORT
void ritual_set_16LogXYPolarDomain10m_logLeftX(
    LogXYPolarDomain *self,
    qreal value) {
  self->m_logLeftX = value;
}

//  reads the data member qreal LogXYPolarDomain::m_logRightX
extern "C" Q_DECL_EXPORT
qreal ritual_get_16LogXYPolarDomain11m_logRightX(LogXYPolarDomain *self) {
  return self->m_logRightX;
}

//  writes the data member qreal LogXYPolarDomain::m_logRightX
extern "C" Q_DECL_EXPORT
void ritual_set_16LogXYPolarDomain11m_logRightX(
    LogXYPolarDomain *self,
    qreal value) {
  self->m_logRightX = value;
}

//  reads the data member qreal LogXYPolarDomain::m_logBaseX
extern "C" Q_DECL_EXPORT
qreal ritual_get_16LogXYPolarDomain10m_logBaseX(LogXYPolarDomain *self) {
  return self->m_logBaseX;
}

//  writes the data member qreal LogXYPolarDomain::m_logBaseX
extern "C" Q_DECL_EXPORT
void ritual_set_16LogXYPolarDomain10m_logBaseX(
    LogXYPolarDomain *self,
    qreal value) {
  self->m_logBaseX = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  qreal LogXYPolarDomain::toAngularCoordinate(qreal value, bool &ok) const
extern "C" Q_DECL_EXPORT
qreal ritual_own_ZNK16LogXYPolarDomain19toAngularCoordinateEdRb(
    const LogXYPolarDomain *self,
    qreal value,
    bool *ok) {
  return static_cast<const OwnLogXYPolarDomain *>(self)->OwnLogXYPolarDomain::toAngularCoordinate(
      value,
      *ok);
}

//  qreal LogXYPolarDomain::toRadialCoordinate(qreal value, bool &ok) const
extern "C" Q_DECL_EXPORT
qreal ritual_own_ZNK16LogXYPolarDomain18toRadialCoordinateEdRb(
    const LogXYPolarDomain *self,
    qreal value,
    bool *ok) {
  return static_cast<const OwnLogXYPolarDomain *>(self)->OwnLogXYPolarDomain::toRadialCoordinate(
      value,
      *ok);
}
