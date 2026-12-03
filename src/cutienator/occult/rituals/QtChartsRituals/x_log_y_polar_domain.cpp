//  Written by dev_tooling.RitualGenerator from the records of
//  QtCharts/6.12.0/QtCharts/private/xlogypolardomain_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCharts/6.12.0/QtCharts/private/qchartglobal_p.h>
#include <QtCharts/QtCharts>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCharts/6.12.0/QtCharts/private/xlogypolardomain_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qrect.h>
#include <QtCore/qpoint.h>
#include <QtCore/qsize.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  Only a class built on XLogYPolarDomain may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnXLogYPolarDomain : XLogYPolarDomain {
  using XLogYPolarDomain::toAngularCoordinate;
  using XLogYPolarDomain::toRadialCoordinate;
};

//  A XLogYPolarDomain that Python can take functions over in. Every XLogYPolarDomain
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef int (*CuteXLogYPolarDomainCall0)(const void *, int *);
typedef void (*CuteXLogYPolarDomainCall1)(const void *, qreal, qreal, qreal, qreal, int *);
typedef void (*CuteXLogYPolarDomainCall2)(const void *, const QRectF *, int *);
typedef void (*CuteXLogYPolarDomainCall3)(const void *, const QRectF *, int *);
typedef void (*CuteXLogYPolarDomainCall4)(const void *, qreal, qreal, int *);
typedef const QPointF * (*CuteXLogYPolarDomainCall5)(const void *, const QPointF *, int *);
typedef bool (*CuteXLogYPolarDomainCall6)(const void *, QAbstractAxis *, int *);
typedef bool (*CuteXLogYPolarDomainCall7)(const void *, QAbstractAxis *, int *);
typedef qreal (*CuteXLogYPolarDomainCall8)(const void *, qreal, bool *, int *);
typedef qreal (*CuteXLogYPolarDomainCall9)(const void *, qreal, bool *, int *);
typedef void (*CuteXLogYPolarDomainCall10)(const void *, const QSizeF *, int *);
typedef const QPointF * (*CuteXLogYPolarDomainCall11)(const void *, const QPointF *, bool *, int *);
typedef const QList<QPointF> * (*CuteXLogYPolarDomainCall12)(const void *, const QList<QPointF> *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteXLogYPolarDomainCall13)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteXLogYPolarDomainCall14)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteXLogYPolarDomainCall15)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteXLogYPolarDomainCall16)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteXLogYPolarDomainCall17)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteXLogYPolarDomainCall18)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteXLogYPolarDomainCall19)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteXLogYPolarDomain : public XLogYPolarDomain {
public:
  using XLogYPolarDomain::XLogYPolarDomain;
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

  //  DomainType XLogYPolarDomain::type()
  AbstractDomain::DomainType type() override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteXLogYPolarDomainCall0 cuteCall = reinterpret_cast<CuteXLogYPolarDomainCall0>(taken[0]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<AbstractDomain::DomainType>(cuteGiven);
    }
    return XLogYPolarDomain::type();
  }

  //  void XLogYPolarDomain::setRange(qreal minX, qreal maxX, qreal minY,
  //      qreal maxY)
  void setRange(qreal minX, qreal maxX, qreal minY, qreal maxY) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteXLogYPolarDomainCall1 cuteCall = reinterpret_cast<CuteXLogYPolarDomainCall1>(taken[1]);
      cuteCall(this, minX, maxX, minY, maxY, &cuteHandled);
      if (cuteHandled) return;
    }
    XLogYPolarDomain::setRange(minX, maxX, minY, maxY);
  }

  //  void XLogYPolarDomain::zoomIn(const QRectF &rect)
  void zoomIn(const QRectF &rect) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteXLogYPolarDomainCall2 cuteCall = reinterpret_cast<CuteXLogYPolarDomainCall2>(taken[2]);
      cuteCall(this, &rect, &cuteHandled);
      if (cuteHandled) return;
    }
    XLogYPolarDomain::zoomIn(rect);
  }

  //  void XLogYPolarDomain::zoomOut(const QRectF &rect)
  void zoomOut(const QRectF &rect) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteXLogYPolarDomainCall3 cuteCall = reinterpret_cast<CuteXLogYPolarDomainCall3>(taken[3]);
      cuteCall(this, &rect, &cuteHandled);
      if (cuteHandled) return;
    }
    XLogYPolarDomain::zoomOut(rect);
  }

  //  void XLogYPolarDomain::move(qreal dx, qreal dy)
  void move(qreal dx, qreal dy) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteXLogYPolarDomainCall4 cuteCall = reinterpret_cast<CuteXLogYPolarDomainCall4>(taken[4]);
      cuteCall(this, dx, dy, &cuteHandled);
      if (cuteHandled) return;
    }
    XLogYPolarDomain::move(dx, dy);
  }

  //  QPointF XLogYPolarDomain::calculateDomainPoint(const QPointF &point)
  //      const
  QPointF calculateDomainPoint(const QPointF &point) const override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteXLogYPolarDomainCall5 cuteCall = reinterpret_cast<CuteXLogYPolarDomainCall5>(taken[5]);
      const QPointF * cuteGiven = cuteCall(this, &point, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return XLogYPolarDomain::calculateDomainPoint(point);
  }

  //  bool XLogYPolarDomain::attachAxis(QAbstractAxis *axis)
  bool attachAxis(QAbstractAxis *axis) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteXLogYPolarDomainCall6 cuteCall = reinterpret_cast<CuteXLogYPolarDomainCall6>(taken[6]);
      bool cuteGiven = cuteCall(this, axis, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return XLogYPolarDomain::attachAxis(axis);
  }

  //  bool XLogYPolarDomain::detachAxis(QAbstractAxis *axis)
  bool detachAxis(QAbstractAxis *axis) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteXLogYPolarDomainCall7 cuteCall = reinterpret_cast<CuteXLogYPolarDomainCall7>(taken[7]);
      bool cuteGiven = cuteCall(this, axis, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return XLogYPolarDomain::detachAxis(axis);
  }

  //  qreal XLogYPolarDomain::toAngularCoordinate(qreal value, bool &ok)
  //      const
  qreal toAngularCoordinate(qreal value, bool &ok) const override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteXLogYPolarDomainCall8 cuteCall = reinterpret_cast<CuteXLogYPolarDomainCall8>(taken[8]);
      qreal cuteGiven = cuteCall(this, value, &ok, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return XLogYPolarDomain::toAngularCoordinate(value, ok);
  }

  //  qreal XLogYPolarDomain::toRadialCoordinate(qreal value, bool &ok)
  //      const
  qreal toRadialCoordinate(qreal value, bool &ok) const override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteXLogYPolarDomainCall9 cuteCall = reinterpret_cast<CuteXLogYPolarDomainCall9>(taken[9]);
      qreal cuteGiven = cuteCall(this, value, &ok, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return XLogYPolarDomain::toRadialCoordinate(value, ok);
  }

  //  void PolarDomain::setSize(const QSizeF &size)
  void setSize(const QSizeF &size) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteXLogYPolarDomainCall10 cuteCall = reinterpret_cast<CuteXLogYPolarDomainCall10>(taken[10]);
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
      CuteXLogYPolarDomainCall11 cuteCall = reinterpret_cast<CuteXLogYPolarDomainCall11>(taken[11]);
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
      CuteXLogYPolarDomainCall12 cuteCall = reinterpret_cast<CuteXLogYPolarDomainCall12>(taken[12]);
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
      CuteXLogYPolarDomainCall13 cuteCall = reinterpret_cast<CuteXLogYPolarDomainCall13>(taken[13]);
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
      CuteXLogYPolarDomainCall14 cuteCall = reinterpret_cast<CuteXLogYPolarDomainCall14>(taken[14]);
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
      CuteXLogYPolarDomainCall15 cuteCall = reinterpret_cast<CuteXLogYPolarDomainCall15>(taken[15]);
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
      CuteXLogYPolarDomainCall16 cuteCall = reinterpret_cast<CuteXLogYPolarDomainCall16>(taken[16]);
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
      CuteXLogYPolarDomainCall17 cuteCall = reinterpret_cast<CuteXLogYPolarDomainCall17>(taken[17]);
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
      CuteXLogYPolarDomainCall18 cuteCall = reinterpret_cast<CuteXLogYPolarDomainCall18>(taken[18]);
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
      CuteXLogYPolarDomainCall19 cuteCall = reinterpret_cast<CuteXLogYPolarDomainCall19>(taken[19]);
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
    return cuteClassMeta ? cuteClassMeta : XLogYPolarDomain::metaObject();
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
    return XLogYPolarDomain::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *XLogYPolarDomain::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK16XLogYPolarDomain10metaObjectEv(
    const XLogYPolarDomain *self) {
  return self->metaObject();
}

//  void *XLogYPolarDomain::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN16XLogYPolarDomain11qt_metacastEPKc(
    XLogYPolarDomain *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int XLogYPolarDomain::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN16XLogYPolarDomain11qt_metacallEN11QMetaObject4CallEiPPv(
    XLogYPolarDomain *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString XLogYPolarDomain::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN16XLogYPolarDomain2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(XLogYPolarDomain::tr(s, c, n));
}

//  XLogYPolarDomain::XLogYPolarDomain(QObject *object)
extern "C" Q_DECL_EXPORT
XLogYPolarDomain *ritual_ZN16XLogYPolarDomainC1EP7QObject(QObject *object) {
  return new CuteXLogYPolarDomain(object);
}

//  XLogYPolarDomain::~XLogYPolarDomain()
extern "C" Q_DECL_EXPORT
void ritual_ZN16XLogYPolarDomainD1Ev(XLogYPolarDomain *self) {
  delete self;
}

//  DomainType XLogYPolarDomain::type()
extern "C" Q_DECL_EXPORT
AbstractDomain::DomainType ritual_ZN16XLogYPolarDomain4typeEv(
    XLogYPolarDomain *self) {
  return self->type();
}

//  void XLogYPolarDomain::setRange(qreal minX, qreal maxX, qreal minY, qreal
//      maxY)
extern "C" Q_DECL_EXPORT
void ritual_ZN16XLogYPolarDomain8setRangeEdddd(
    XLogYPolarDomain *self,
    qreal minX,
    qreal maxX,
    qreal minY,
    qreal maxY) {
  self->setRange(minX, maxX, minY, maxY);
}

//  void XLogYPolarDomain::zoomIn(const QRectF &rect)
extern "C" Q_DECL_EXPORT
void ritual_ZN16XLogYPolarDomain6zoomInERK6QRectF(
    XLogYPolarDomain *self,
    const QRectF *rect) {
  self->zoomIn(*rect);
}

//  void XLogYPolarDomain::zoomOut(const QRectF &rect)
extern "C" Q_DECL_EXPORT
void ritual_ZN16XLogYPolarDomain7zoomOutERK6QRectF(
    XLogYPolarDomain *self,
    const QRectF *rect) {
  self->zoomOut(*rect);
}

//  void XLogYPolarDomain::move(qreal dx, qreal dy)
extern "C" Q_DECL_EXPORT
void ritual_ZN16XLogYPolarDomain4moveEdd(
    XLogYPolarDomain *self,
    qreal dx,
    qreal dy) {
  self->move(dx, dy);
}

//  QPointF XLogYPolarDomain::calculateDomainPoint(const QPointF &point)
//      const
extern "C" Q_DECL_EXPORT
QPointF *ritual_ZNK16XLogYPolarDomain20calculateDomainPointERK7QPointF(
    const XLogYPolarDomain *self,
    const QPointF *point) {
  return new QPointF(self->calculateDomainPoint(*point));
}

//  bool XLogYPolarDomain::attachAxis(QAbstractAxis *axis)
extern "C" Q_DECL_EXPORT
bool ritual_ZN16XLogYPolarDomain10attachAxisEP13QAbstractAxis(
    XLogYPolarDomain *self,
    QAbstractAxis *axis) {
  return self->attachAxis(axis);
}

//  bool XLogYPolarDomain::detachAxis(QAbstractAxis *axis)
extern "C" Q_DECL_EXPORT
bool ritual_ZN16XLogYPolarDomain10detachAxisEP13QAbstractAxis(
    XLogYPolarDomain *self,
    QAbstractAxis *axis) {
  return self->detachAxis(axis);
}

//  void XLogYPolarDomain::handleVerticalAxisBaseChanged(qreal baseY)
extern "C" Q_DECL_EXPORT
void ritual_ZN16XLogYPolarDomain29handleVerticalAxisBaseChangedEd(
    XLogYPolarDomain *self,
    qreal baseY) {
  self->handleVerticalAxisBaseChanged(baseY);
}

//  qreal XLogYPolarDomain::toAngularCoordinate(qreal value, bool &ok) const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK16XLogYPolarDomain19toAngularCoordinateEdRb(
    const XLogYPolarDomain *self,
    qreal value,
    bool *ok) {
  return self->toAngularCoordinate(value, *ok);
}

//  qreal XLogYPolarDomain::toRadialCoordinate(qreal value, bool &ok) const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK16XLogYPolarDomain18toRadialCoordinateEdRb(
    const XLogYPolarDomain *self,
    qreal value,
    bool *ok) {
  return self->toRadialCoordinate(value, *ok);
}

//  a Python function taken by a CuteXLogYPolarDomain, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_XLogYPolarDomain(
    XLogYPolarDomain *self,
    const char *key,
    void *call) {
  return static_cast<CuteXLogYPolarDomain *>(self)->take(key, call);
}

//  the method list moc wrote for XLogYPolarDomain, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_XLogYPolarDomain() {
  return &XLogYPolarDomain::staticMetaObject;
}

//  DomainType XLogYPolarDomain::type()
extern "C" Q_DECL_EXPORT
AbstractDomain::DomainType ritual_own_ZN16XLogYPolarDomain4typeEv(
    XLogYPolarDomain *self) {
  return self->XLogYPolarDomain::type();
}

//  void XLogYPolarDomain::setRange(qreal minX, qreal maxX, qreal minY, qreal
//      maxY)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN16XLogYPolarDomain8setRangeEdddd(
    XLogYPolarDomain *self,
    qreal minX,
    qreal maxX,
    qreal minY,
    qreal maxY) {
  self->XLogYPolarDomain::setRange(minX, maxX, minY, maxY);
}

//  void XLogYPolarDomain::zoomIn(const QRectF &rect)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN16XLogYPolarDomain6zoomInERK6QRectF(
    XLogYPolarDomain *self,
    const QRectF *rect) {
  self->XLogYPolarDomain::zoomIn(*rect);
}

//  void XLogYPolarDomain::zoomOut(const QRectF &rect)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN16XLogYPolarDomain7zoomOutERK6QRectF(
    XLogYPolarDomain *self,
    const QRectF *rect) {
  self->XLogYPolarDomain::zoomOut(*rect);
}

//  void XLogYPolarDomain::move(qreal dx, qreal dy)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN16XLogYPolarDomain4moveEdd(
    XLogYPolarDomain *self,
    qreal dx,
    qreal dy) {
  self->XLogYPolarDomain::move(dx, dy);
}

//  QPointF XLogYPolarDomain::calculateDomainPoint(const QPointF &point)
//      const
extern "C" Q_DECL_EXPORT
QPointF *ritual_own_ZNK16XLogYPolarDomain20calculateDomainPointERK7QPointF(
    const XLogYPolarDomain *self,
    const QPointF *point) {
  return new QPointF(self->XLogYPolarDomain::calculateDomainPoint(*point));
}

//  bool XLogYPolarDomain::attachAxis(QAbstractAxis *axis)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN16XLogYPolarDomain10attachAxisEP13QAbstractAxis(
    XLogYPolarDomain *self,
    QAbstractAxis *axis) {
  return self->XLogYPolarDomain::attachAxis(axis);
}

//  bool XLogYPolarDomain::detachAxis(QAbstractAxis *axis)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN16XLogYPolarDomain10detachAxisEP13QAbstractAxis(
    XLogYPolarDomain *self,
    QAbstractAxis *axis) {
  return self->XLogYPolarDomain::detachAxis(axis);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member qreal XLogYPolarDomain::m_logInnerY
extern "C" Q_DECL_EXPORT
qreal ritual_get_16XLogYPolarDomain11m_logInnerY(XLogYPolarDomain *self) {
  return self->m_logInnerY;
}

//  writes the data member qreal XLogYPolarDomain::m_logInnerY
extern "C" Q_DECL_EXPORT
void ritual_set_16XLogYPolarDomain11m_logInnerY(
    XLogYPolarDomain *self,
    qreal value) {
  self->m_logInnerY = value;
}

//  reads the data member qreal XLogYPolarDomain::m_logOuterY
extern "C" Q_DECL_EXPORT
qreal ritual_get_16XLogYPolarDomain11m_logOuterY(XLogYPolarDomain *self) {
  return self->m_logOuterY;
}

//  writes the data member qreal XLogYPolarDomain::m_logOuterY
extern "C" Q_DECL_EXPORT
void ritual_set_16XLogYPolarDomain11m_logOuterY(
    XLogYPolarDomain *self,
    qreal value) {
  self->m_logOuterY = value;
}

//  reads the data member qreal XLogYPolarDomain::m_logBaseY
extern "C" Q_DECL_EXPORT
qreal ritual_get_16XLogYPolarDomain10m_logBaseY(XLogYPolarDomain *self) {
  return self->m_logBaseY;
}

//  writes the data member qreal XLogYPolarDomain::m_logBaseY
extern "C" Q_DECL_EXPORT
void ritual_set_16XLogYPolarDomain10m_logBaseY(
    XLogYPolarDomain *self,
    qreal value) {
  self->m_logBaseY = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  qreal XLogYPolarDomain::toAngularCoordinate(qreal value, bool &ok) const
extern "C" Q_DECL_EXPORT
qreal ritual_own_ZNK16XLogYPolarDomain19toAngularCoordinateEdRb(
    const XLogYPolarDomain *self,
    qreal value,
    bool *ok) {
  return static_cast<const OwnXLogYPolarDomain *>(self)->OwnXLogYPolarDomain::toAngularCoordinate(
      value,
      *ok);
}

//  qreal XLogYPolarDomain::toRadialCoordinate(qreal value, bool &ok) const
extern "C" Q_DECL_EXPORT
qreal ritual_own_ZNK16XLogYPolarDomain18toRadialCoordinateEdRb(
    const XLogYPolarDomain *self,
    qreal value,
    bool *ok) {
  return static_cast<const OwnXLogYPolarDomain *>(self)->OwnXLogYPolarDomain::toRadialCoordinate(
      value,
      *ok);
}
