//  Written by dev_tooling.RitualGenerator from the records of
//  QtCharts/6.12.0/QtCharts/private/polardomain_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtCharts/6.12.0/QtCharts/private/qchartglobal_p.h>
#include <QtCharts/QtCharts>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCharts/6.12.0/QtCharts/private/polardomain_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qsize.h>
#include <QtCore/qpoint.h>
#include <QtCore/qrect.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>

//  A PolarDomain that Python can take functions over in. Every PolarDomain
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CutePolarDomainCall0)(const void *, const QSizeF *, int *);
typedef const QPointF * (*CutePolarDomainCall1)(const void *, const QPointF *, bool *, int *);
typedef const QList<QPointF> * (*CutePolarDomainCall2)(const void *, const QList<QPointF> *, int *);
typedef qreal (*CutePolarDomainCall3)(const void *, qreal, bool *, int *);
typedef qreal (*CutePolarDomainCall4)(const void *, qreal, bool *, int *);
typedef int (*CutePolarDomainCall5)(const void *, int *);
typedef void (*CutePolarDomainCall6)(const void *, qreal, qreal, qreal, qreal, int *);
typedef void (*CutePolarDomainCall7)(const void *, const QRectF *, int *);
typedef void (*CutePolarDomainCall8)(const void *, const QRectF *, int *);
typedef void (*CutePolarDomainCall9)(const void *, qreal, qreal, int *);
typedef const QPointF * (*CutePolarDomainCall10)(const void *, const QPointF *, int *);
typedef bool (*CutePolarDomainCall11)(const void *, QAbstractAxis *, int *);
typedef bool (*CutePolarDomainCall12)(const void *, QAbstractAxis *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CutePolarDomainCall13)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CutePolarDomainCall14)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CutePolarDomainCall15)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CutePolarDomainCall16)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CutePolarDomainCall17)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CutePolarDomainCall18)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CutePolarDomainCall19)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CutePolarDomain : public PolarDomain {
public:
  using PolarDomain::PolarDomain;
  void *taken[20] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN14AbstractDomain7setSizeERK6QSizeF")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK14AbstractDomain22calculateGeometryPointERK7QPointFRb")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK14AbstractDomain23calculateGeometryPointsERK5QListI7QPointFE")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11PolarDomain19toAngularCoordinateEdRb")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11PolarDomain18toRadialCoordinateEdRb")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14AbstractDomain4typeEv")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14AbstractDomain8setRangeEdddd")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14AbstractDomain6zoomInERK6QRectF")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14AbstractDomain7zoomOutERK6QRectF")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14AbstractDomain4moveEdd")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK14AbstractDomain20calculateDomainPointERK7QPointF")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14AbstractDomain10attachAxisEP13QAbstractAxis")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14AbstractDomain10detachAxisEP13QAbstractAxis")) {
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

  //  void PolarDomain::setSize(const QSizeF &size)
  void setSize(const QSizeF &size) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CutePolarDomainCall0 cuteCall = reinterpret_cast<CutePolarDomainCall0>(taken[0]);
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
    if (taken[1]) {
      int cuteHandled = 0;
      CutePolarDomainCall1 cuteCall = reinterpret_cast<CutePolarDomainCall1>(taken[1]);
      const QPointF * cuteGiven = cuteCall(this, &point, &ok, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return PolarDomain::calculateGeometryPoint(point, ok);
  }

  //  QList<QPointF> PolarDomain::calculateGeometryPoints(const
  //      QList<QPointF> &list) const
  QList<QPointF> calculateGeometryPoints(
      const QList<QPointF> &list) const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CutePolarDomainCall2 cuteCall = reinterpret_cast<CutePolarDomainCall2>(taken[2]);
      const QList<QPointF> * cuteGiven = cuteCall(this, &list, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return PolarDomain::calculateGeometryPoints(list);
  }

  //  qreal PolarDomain::toAngularCoordinate(qreal value, bool &ok) const
  qreal toAngularCoordinate(qreal value, bool &ok) const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CutePolarDomainCall3 cuteCall = reinterpret_cast<CutePolarDomainCall3>(taken[3]);
      qreal cuteGiven = cuteCall(this, value, &ok, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return qreal();
  }

  //  qreal PolarDomain::toRadialCoordinate(qreal value, bool &ok) const
  qreal toRadialCoordinate(qreal value, bool &ok) const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CutePolarDomainCall4 cuteCall = reinterpret_cast<CutePolarDomainCall4>(taken[4]);
      qreal cuteGiven = cuteCall(this, value, &ok, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return qreal();
  }

  //  DomainType AbstractDomain::type()
  AbstractDomain::DomainType type() override {
    if (taken[5]) {
      int cuteHandled = 0;
      CutePolarDomainCall5 cuteCall = reinterpret_cast<CutePolarDomainCall5>(taken[5]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<AbstractDomain::DomainType>(cuteGiven);
    }
    return AbstractDomain::DomainType();
  }

  //  void AbstractDomain::setRange(qreal minX, qreal maxX, qreal minY,
  //      qreal maxY)
  void setRange(qreal minX, qreal maxX, qreal minY, qreal maxY) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CutePolarDomainCall6 cuteCall = reinterpret_cast<CutePolarDomainCall6>(taken[6]);
      cuteCall(this, minX, maxX, minY, maxY, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void AbstractDomain::zoomIn(const QRectF &rect)
  void zoomIn(const QRectF &rect) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CutePolarDomainCall7 cuteCall = reinterpret_cast<CutePolarDomainCall7>(taken[7]);
      cuteCall(this, &rect, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void AbstractDomain::zoomOut(const QRectF &rect)
  void zoomOut(const QRectF &rect) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CutePolarDomainCall8 cuteCall = reinterpret_cast<CutePolarDomainCall8>(taken[8]);
      cuteCall(this, &rect, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void AbstractDomain::move(qreal dx, qreal dy)
  void move(qreal dx, qreal dy) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CutePolarDomainCall9 cuteCall = reinterpret_cast<CutePolarDomainCall9>(taken[9]);
      cuteCall(this, dx, dy, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  QPointF AbstractDomain::calculateDomainPoint(const QPointF &point)
  //      const
  QPointF calculateDomainPoint(const QPointF &point) const override {
    if (taken[10]) {
      int cuteHandled = 0;
      CutePolarDomainCall10 cuteCall = reinterpret_cast<CutePolarDomainCall10>(taken[10]);
      const QPointF * cuteGiven = cuteCall(this, &point, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QPointF();
  }

  //  bool AbstractDomain::attachAxis(QAbstractAxis *axis)
  bool attachAxis(QAbstractAxis *axis) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CutePolarDomainCall11 cuteCall = reinterpret_cast<CutePolarDomainCall11>(taken[11]);
      bool cuteGiven = cuteCall(this, axis, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return AbstractDomain::attachAxis(axis);
  }

  //  bool AbstractDomain::detachAxis(QAbstractAxis *axis)
  bool detachAxis(QAbstractAxis *axis) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CutePolarDomainCall12 cuteCall = reinterpret_cast<CutePolarDomainCall12>(taken[12]);
      bool cuteGiven = cuteCall(this, axis, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return AbstractDomain::detachAxis(axis);
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CutePolarDomainCall13 cuteCall = reinterpret_cast<CutePolarDomainCall13>(taken[13]);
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
      CutePolarDomainCall14 cuteCall = reinterpret_cast<CutePolarDomainCall14>(taken[14]);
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
      CutePolarDomainCall15 cuteCall = reinterpret_cast<CutePolarDomainCall15>(taken[15]);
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
      CutePolarDomainCall16 cuteCall = reinterpret_cast<CutePolarDomainCall16>(taken[16]);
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
      CutePolarDomainCall17 cuteCall = reinterpret_cast<CutePolarDomainCall17>(taken[17]);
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
      CutePolarDomainCall18 cuteCall = reinterpret_cast<CutePolarDomainCall18>(taken[18]);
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
      CutePolarDomainCall19 cuteCall = reinterpret_cast<CutePolarDomainCall19>(taken[19]);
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
    return cuteClassMeta ? cuteClassMeta : PolarDomain::metaObject();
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
    return PolarDomain::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *PolarDomain::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK11PolarDomain10metaObjectEv(
    const PolarDomain *self) {
  return self->metaObject();
}

//  void *PolarDomain::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN11PolarDomain11qt_metacastEPKc(
    PolarDomain *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int PolarDomain::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN11PolarDomain11qt_metacallEN11QMetaObject4CallEiPPv(
    PolarDomain *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString PolarDomain::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN11PolarDomain2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(PolarDomain::tr(s, c, n));
}

//  PolarDomain::~PolarDomain()
extern "C" Q_DECL_EXPORT
void ritual_ZN11PolarDomainD1Ev(PolarDomain *self) {
  delete self;
}

//  void PolarDomain::setSize(const QSizeF &size)
extern "C" Q_DECL_EXPORT
void ritual_ZN11PolarDomain7setSizeERK6QSizeF(
    PolarDomain *self,
    const QSizeF *size) {
  self->setSize(*size);
}

//  QPointF PolarDomain::calculateGeometryPoint(const QPointF &point, bool
//      &ok) const
extern "C" Q_DECL_EXPORT
QPointF *ritual_ZNK11PolarDomain22calculateGeometryPointERK7QPointFRb(
    const PolarDomain *self,
    const QPointF *point,
    bool *ok) {
  return new QPointF(self->calculateGeometryPoint(*point, *ok));
}

//  QList<QPointF> PolarDomain::calculateGeometryPoints(const QList<QPointF>
//      &list) const
extern "C" Q_DECL_EXPORT
QList<QPointF> *ritual_ZNK11PolarDomain23calculateGeometryPointsERK5QListI7QPointFE(
    const PolarDomain *self,
    const QList<QPointF> *list) {
  return new QList<QPointF>(self->calculateGeometryPoints(*list));
}

//  qreal PolarDomain::toAngularCoordinate(qreal value, bool &ok) const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK11PolarDomain19toAngularCoordinateEdRb(
    const PolarDomain *self,
    qreal value,
    bool *ok) {
  return self->toAngularCoordinate(value, *ok);
}

//  qreal PolarDomain::toRadialCoordinate(qreal value, bool &ok) const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK11PolarDomain18toRadialCoordinateEdRb(
    const PolarDomain *self,
    qreal value,
    bool *ok) {
  return self->toRadialCoordinate(value, *ok);
}

//  QPointF PolarDomain::polarCoordinateToPoint(qreal angularCoordinate,
//      qreal radialCoordinate) const
extern "C" Q_DECL_EXPORT
QPointF *ritual_ZNK11PolarDomain22polarCoordinateToPointEdd(
    const PolarDomain *self,
    qreal angularCoordinate,
    qreal radialCoordinate) {
  return new QPointF(
      self->polarCoordinateToPoint(
          angularCoordinate,
          radialCoordinate));
}

//  a Python function taken by a CutePolarDomain, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_PolarDomain(
    PolarDomain *self,
    const char *key,
    void *call) {
  return static_cast<CutePolarDomain *>(self)->take(key, call);
}

//  the method list moc wrote for PolarDomain, for the extra method lists of
//      the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_PolarDomain() {
  return &PolarDomain::staticMetaObject;
}

//  void PolarDomain::setSize(const QSizeF &size)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN11PolarDomain7setSizeERK6QSizeF(
    PolarDomain *self,
    const QSizeF *size) {
  self->PolarDomain::setSize(*size);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QPointF PolarDomain::m_center
extern "C" Q_DECL_EXPORT
QPointF *ritual_get_11PolarDomain8m_center(PolarDomain *self) {
  return &self->m_center;
}

//  writes the data member QPointF PolarDomain::m_center
extern "C" Q_DECL_EXPORT
void ritual_set_11PolarDomain8m_center(
    PolarDomain *self,
    const QPointF *value) {
  self->m_center = *value;
}

//  reads the data member qreal PolarDomain::m_radius
extern "C" Q_DECL_EXPORT
qreal ritual_get_11PolarDomain8m_radius(PolarDomain *self) {
  return self->m_radius;
}

//  writes the data member qreal PolarDomain::m_radius
extern "C" Q_DECL_EXPORT
void ritual_set_11PolarDomain8m_radius(PolarDomain *self, qreal value) {
  self->m_radius = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  PolarDomain::PolarDomain(QObject *object)
extern "C" Q_DECL_EXPORT
PolarDomain *ritual_ZN11PolarDomainC1EP7QObject(QObject *object) {
  return new CutePolarDomain(object);
}

//  QPointF PolarDomain::calculateGeometryPoint(const QPointF &point, bool
//      &ok) const
extern "C" Q_DECL_EXPORT
QPointF *ritual_own_ZNK11PolarDomain22calculateGeometryPointERK7QPointFRb(
    const PolarDomain *self,
    const QPointF *point,
    bool *ok) {
  return new QPointF(self->PolarDomain::calculateGeometryPoint(*point, *ok));
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QList<QPointF> PolarDomain::calculateGeometryPoints(const QList<QPointF>
//      &list) const
extern "C" Q_DECL_EXPORT
QList<QPointF> *ritual_own_ZNK11PolarDomain23calculateGeometryPointsERK5QListI7QPointFE(
    const PolarDomain *self,
    const QList<QPointF> *list) {
  return new QList<QPointF>(
      self->PolarDomain::calculateGeometryPoints(
          *list));
}
