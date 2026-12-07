//  Written by dev_tooling.RitualGenerator from the records of
//  QtPositioning/6.12.0/QtPositioning/private/qgeopath_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtPositioning/private/qpositioningglobal_p.h>
#include <QtPositioning/QtPositioning>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtPositioning/private/qgeopath_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtPositioning/qgeocoordinate.h>
#include <QtPositioning/qgeorectangle.h>
#include <QtCore/qlist.h>
#include <cstring>

//  A QGeoPathPrivate that Python can take functions over in. Every QGeoPathPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void * (*CuteQGeoPathPrivateCall0)(const void *, int *);
typedef bool (*CuteQGeoPathPrivateCall1)(const void *, const QGeoCoordinate *, int *);
typedef size_t (*CuteQGeoPathPrivateCall2)(const void *, size_t, int *);
typedef bool (*CuteQGeoPathPrivateCall3)(const void *, int *);
typedef bool (*CuteQGeoPathPrivateCall4)(const void *, int *);
typedef const QGeoCoordinate * (*CuteQGeoPathPrivateCall5)(const void *, int *);
typedef const QGeoRectangle * (*CuteQGeoPathPrivateCall6)(const void *, int *);
typedef double (*CuteQGeoPathPrivateCall7)(const void *, qsizetype, qsizetype, int *);
typedef qsizetype (*CuteQGeoPathPrivateCall8)(const void *, int *);
typedef const QGeoCoordinate * (*CuteQGeoPathPrivateCall9)(const void *, qsizetype, int *);
typedef bool (*CuteQGeoPathPrivateCall10)(const void *, const QGeoCoordinate *, int *);
typedef void (*CuteQGeoPathPrivateCall11)(const void *, double, double, int *);
typedef void (*CuteQGeoPathPrivateCall12)(const void *, const QList<QGeoCoordinate> *, int *);
typedef void (*CuteQGeoPathPrivateCall13)(const void *, int *);
typedef void (*CuteQGeoPathPrivateCall14)(const void *, const QGeoCoordinate *, int *);
typedef void (*CuteQGeoPathPrivateCall15)(const void *, qsizetype, const QGeoCoordinate *, int *);
typedef void (*CuteQGeoPathPrivateCall16)(const void *, qsizetype, const QGeoCoordinate *, int *);
typedef void (*CuteQGeoPathPrivateCall17)(const void *, const QGeoCoordinate *, int *);
typedef void (*CuteQGeoPathPrivateCall18)(const void *, qsizetype, int *);
typedef void (*CuteQGeoPathPrivateCall19)(const void *, int *);
class CuteQGeoPathPrivate : public QGeoPathPrivate {
public:
  using QGeoPathPrivate::QGeoPathPrivate;
  CuteQGeoPathPrivate(const QGeoPathPrivate & other) : QGeoPathPrivate(other) {}
  void *taken[20] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK16QGeoShapePrivate5cloneEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QGeoShapePrivate8containsERK14QGeoCoordinate")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QGeoShapePrivate4hashEm")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QGeoShapePrivate7isValidEv")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QGeoShapePrivate7isEmptyEv")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QGeoShapePrivate6centerEv")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QGeoShapePrivate20boundingGeoRectangleEv")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK19QGeoPathPrivateBase6lengthExx")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK19QGeoPathPrivateBase4sizeEv")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK19QGeoPathPrivateBase12coordinateAtEx")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK19QGeoPathPrivateBase18containsCoordinateERK14QGeoCoordinate")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN19QGeoPathPrivateBase9translateEdd")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN19QGeoPathPrivateBase7setPathERK5QListI14QGeoCoordinateE")) {
      taken[12] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN19QGeoPathPrivateBase9clearPathEv")) {
      taken[13] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN19QGeoPathPrivateBase13addCoordinateERK14QGeoCoordinate")) {
      taken[14] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN19QGeoPathPrivateBase16insertCoordinateExRK14QGeoCoordinate")) {
      taken[15] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN19QGeoPathPrivateBase17replaceCoordinateExRK14QGeoCoordinate")) {
      taken[16] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN19QGeoPathPrivateBase16removeCoordinateERK14QGeoCoordinate")) {
      taken[17] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN19QGeoPathPrivateBase16removeCoordinateEx")) {
      taken[18] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN19QGeoPathPrivateBase9markDirtyEv")) {
      taken[19] = call;
      return true;
    }
    return false;
  }

  //  QGeoShapePrivate *QGeoPathPrivate::clone() const
  QGeoShapePrivate *clone() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQGeoPathPrivateCall0 cuteCall = reinterpret_cast<CuteQGeoPathPrivateCall0>(taken[0]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QGeoShapePrivate *>(cuteGiven);
    }
    return QGeoPathPrivate::clone();
  }

  //  bool QGeoPathPrivate::contains(const QGeoCoordinate &coordinate)
  //      const
  bool contains(const QGeoCoordinate &coordinate) const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQGeoPathPrivateCall1 cuteCall = reinterpret_cast<CuteQGeoPathPrivateCall1>(taken[1]);
      bool cuteGiven = cuteCall(this, &coordinate, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QGeoPathPrivate::contains(coordinate);
  }

  //  size_t QGeoPathPrivate::hash(size_t seed) const
  size_t hash(size_t seed) const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQGeoPathPrivateCall2 cuteCall = reinterpret_cast<CuteQGeoPathPrivateCall2>(taken[2]);
      size_t cuteGiven = cuteCall(this, seed, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QGeoPathPrivate::hash(seed);
  }

  //  bool QGeoPathPrivateBase::isValid() const
  bool isValid() const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQGeoPathPrivateCall3 cuteCall = reinterpret_cast<CuteQGeoPathPrivateCall3>(taken[3]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QGeoPathPrivateBase::isValid();
  }

  //  bool QGeoPathPrivateBase::isEmpty() const
  bool isEmpty() const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQGeoPathPrivateCall4 cuteCall = reinterpret_cast<CuteQGeoPathPrivateCall4>(taken[4]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QGeoPathPrivateBase::isEmpty();
  }

  //  QGeoCoordinate QGeoPathPrivateBase::center() const
  QGeoCoordinate center() const override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQGeoPathPrivateCall5 cuteCall = reinterpret_cast<CuteQGeoPathPrivateCall5>(taken[5]);
      const QGeoCoordinate * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QGeoPathPrivateBase::center();
  }

  //  QGeoRectangle QGeoPathPrivateBase::boundingGeoRectangle() const
  QGeoRectangle boundingGeoRectangle() const override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQGeoPathPrivateCall6 cuteCall = reinterpret_cast<CuteQGeoPathPrivateCall6>(taken[6]);
      const QGeoRectangle * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QGeoPathPrivateBase::boundingGeoRectangle();
  }

  //  double QGeoPathPrivateBase::length(qsizetype indexFrom, qsizetype
  //      indexTo) const
  double length(qsizetype indexFrom, qsizetype indexTo) const override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQGeoPathPrivateCall7 cuteCall = reinterpret_cast<CuteQGeoPathPrivateCall7>(taken[7]);
      double cuteGiven = cuteCall(this, indexFrom, indexTo, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QGeoPathPrivateBase::length(indexFrom, indexTo);
  }

  //  qsizetype QGeoPathPrivateBase::size() const
  qsizetype size() const override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQGeoPathPrivateCall8 cuteCall = reinterpret_cast<CuteQGeoPathPrivateCall8>(taken[8]);
      qsizetype cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QGeoPathPrivateBase::size();
  }

  //  QGeoCoordinate QGeoPathPrivateBase::coordinateAt(qsizetype index)
  //      const
  QGeoCoordinate coordinateAt(qsizetype index) const override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQGeoPathPrivateCall9 cuteCall = reinterpret_cast<CuteQGeoPathPrivateCall9>(taken[9]);
      const QGeoCoordinate * cuteGiven = cuteCall(this, index, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QGeoPathPrivateBase::coordinateAt(index);
  }

  //  bool QGeoPathPrivateBase::containsCoordinate(const QGeoCoordinate
  //      &coordinate) const
  bool containsCoordinate(const QGeoCoordinate &coordinate) const override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQGeoPathPrivateCall10 cuteCall = reinterpret_cast<CuteQGeoPathPrivateCall10>(taken[10]);
      bool cuteGiven = cuteCall(this, &coordinate, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QGeoPathPrivateBase::containsCoordinate(coordinate);
  }

  //  void QGeoPathPrivateBase::translate(double degreesLatitude, double
  //      degreesLongitude)
  void translate(double degreesLatitude, double degreesLongitude) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQGeoPathPrivateCall11 cuteCall = reinterpret_cast<CuteQGeoPathPrivateCall11>(taken[11]);
      cuteCall(this, degreesLatitude, degreesLongitude, &cuteHandled);
      if (cuteHandled) return;
    }
    QGeoPathPrivateBase::translate(degreesLatitude, degreesLongitude);
  }

  //  void QGeoPathPrivateBase::setPath(const QList<QGeoCoordinate> &path)
  void setPath(const QList<QGeoCoordinate> &path) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQGeoPathPrivateCall12 cuteCall = reinterpret_cast<CuteQGeoPathPrivateCall12>(taken[12]);
      cuteCall(this, &path, &cuteHandled);
      if (cuteHandled) return;
    }
    QGeoPathPrivateBase::setPath(path);
  }

  //  void QGeoPathPrivateBase::clearPath()
  void clearPath() override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQGeoPathPrivateCall13 cuteCall = reinterpret_cast<CuteQGeoPathPrivateCall13>(taken[13]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QGeoPathPrivateBase::clearPath();
  }

  //  void QGeoPathPrivateBase::addCoordinate(const QGeoCoordinate
  //      &coordinate)
  void addCoordinate(const QGeoCoordinate &coordinate) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQGeoPathPrivateCall14 cuteCall = reinterpret_cast<CuteQGeoPathPrivateCall14>(taken[14]);
      cuteCall(this, &coordinate, &cuteHandled);
      if (cuteHandled) return;
    }
    QGeoPathPrivateBase::addCoordinate(coordinate);
  }

  //  void QGeoPathPrivateBase::insertCoordinate(qsizetype index, const
  //      QGeoCoordinate &coordinate)
  void insertCoordinate(
      qsizetype index,
      const QGeoCoordinate &coordinate) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQGeoPathPrivateCall15 cuteCall = reinterpret_cast<CuteQGeoPathPrivateCall15>(taken[15]);
      cuteCall(this, index, &coordinate, &cuteHandled);
      if (cuteHandled) return;
    }
    QGeoPathPrivateBase::insertCoordinate(index, coordinate);
  }

  //  void QGeoPathPrivateBase::replaceCoordinate(qsizetype index, const
  //      QGeoCoordinate &coordinate)
  void replaceCoordinate(
      qsizetype index,
      const QGeoCoordinate &coordinate) override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQGeoPathPrivateCall16 cuteCall = reinterpret_cast<CuteQGeoPathPrivateCall16>(taken[16]);
      cuteCall(this, index, &coordinate, &cuteHandled);
      if (cuteHandled) return;
    }
    QGeoPathPrivateBase::replaceCoordinate(index, coordinate);
  }

  //  void QGeoPathPrivateBase::removeCoordinate(const QGeoCoordinate
  //      &coordinate)
  void removeCoordinate(const QGeoCoordinate &coordinate) override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQGeoPathPrivateCall17 cuteCall = reinterpret_cast<CuteQGeoPathPrivateCall17>(taken[17]);
      cuteCall(this, &coordinate, &cuteHandled);
      if (cuteHandled) return;
    }
    QGeoPathPrivateBase::removeCoordinate(coordinate);
  }

  //  void QGeoPathPrivateBase::removeCoordinate(qsizetype index)
  void removeCoordinate(qsizetype index) override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQGeoPathPrivateCall18 cuteCall = reinterpret_cast<CuteQGeoPathPrivateCall18>(taken[18]);
      cuteCall(this, index, &cuteHandled);
      if (cuteHandled) return;
    }
    QGeoPathPrivateBase::removeCoordinate(index);
  }

  //  void QGeoPathPrivateBase::markDirty()
  void markDirty() override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQGeoPathPrivateCall19 cuteCall = reinterpret_cast<CuteQGeoPathPrivateCall19>(taken[19]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QGeoPathPrivateBase::markDirty();
  }
};

//  QGeoPathPrivate::QGeoPathPrivate()
extern "C" Q_DECL_EXPORT
QGeoPathPrivate *ritual_ZN15QGeoPathPrivateC1Ev() {
  return new CuteQGeoPathPrivate();
}

//  QGeoPathPrivate::QGeoPathPrivate(const QList<QGeoCoordinate> &path, const
//      qreal width)
extern "C" Q_DECL_EXPORT
QGeoPathPrivate *ritual_ZN15QGeoPathPrivateC1ERK5QListI14QGeoCoordinateEd(
    const QList<QGeoCoordinate> *path,
    qreal width) {
  return new CuteQGeoPathPrivate(*path, width);
}

//  QGeoPathPrivate::~QGeoPathPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QGeoPathPrivateD1Ev(QGeoPathPrivate *self) {
  delete self;
}

//  QGeoShapePrivate *QGeoPathPrivate::clone() const
extern "C" Q_DECL_EXPORT
QGeoShapePrivate *ritual_ZNK15QGeoPathPrivate5cloneEv(
    const QGeoPathPrivate *self) {
  return self->clone();
}

//  bool QGeoPathPrivate::operator==(const QGeoShapePrivate &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QGeoPathPrivateeqERK16QGeoShapePrivate(
    const QGeoPathPrivate *self,
    const QGeoShapePrivate *other) {
  return self->operator==(*other);
}

//  bool QGeoPathPrivate::contains(const QGeoCoordinate &coordinate) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QGeoPathPrivate8containsERK14QGeoCoordinate(
    const QGeoPathPrivate *self,
    const QGeoCoordinate *coordinate) {
  return self->contains(*coordinate);
}

//  size_t QGeoPathPrivate::hash(size_t seed) const
extern "C" Q_DECL_EXPORT
size_t ritual_ZNK15QGeoPathPrivate4hashEm(
    const QGeoPathPrivate *self,
    size_t seed) {
  return self->hash(seed);
}

//  bool QGeoPathPrivate::lineContains(const QGeoCoordinate &coordinate)
//      const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QGeoPathPrivate12lineContainsERK14QGeoCoordinate(
    const QGeoPathPrivate *self,
    const QGeoCoordinate *coordinate) {
  return self->lineContains(*coordinate);
}

//  qreal QGeoPathPrivate::width() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK15QGeoPathPrivate5widthEv(const QGeoPathPrivate *self) {
  return self->width();
}

//  void QGeoPathPrivate::setWidth(const qreal &width)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QGeoPathPrivate8setWidthERKd(
    QGeoPathPrivate *self,
    qreal width) {
  self->setWidth(width);
}

//  a Python function taken by a CuteQGeoPathPrivate, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QGeoPathPrivate(
    QGeoPathPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQGeoPathPrivate *>(self)->take(key, call);
}

//  QGeoShapePrivate *QGeoPathPrivate::clone() const
extern "C" Q_DECL_EXPORT
QGeoShapePrivate *ritual_own_ZNK15QGeoPathPrivate5cloneEv(
    const QGeoPathPrivate *self) {
  return self->QGeoPathPrivate::clone();
}

//  bool QGeoPathPrivate::contains(const QGeoCoordinate &coordinate) const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK15QGeoPathPrivate8containsERK14QGeoCoordinate(
    const QGeoPathPrivate *self,
    const QGeoCoordinate *coordinate) {
  return self->QGeoPathPrivate::contains(*coordinate);
}

//  size_t QGeoPathPrivate::hash(size_t seed) const
extern "C" Q_DECL_EXPORT
size_t ritual_own_ZNK15QGeoPathPrivate4hashEm(
    const QGeoPathPrivate *self,
    size_t seed) {
  return self->QGeoPathPrivate::hash(seed);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QGeoPathPrivate::QGeoPathPrivate(const QGeoPathPrivate &other)
extern "C" Q_DECL_EXPORT
QGeoPathPrivate *ritual_ZN15QGeoPathPrivateC1ERKS_(
    const QGeoPathPrivate *other) {
  return new CuteQGeoPathPrivate(*other);
}

//  reads the data member qreal QGeoPathPrivate::m_width
extern "C" Q_DECL_EXPORT
qreal ritual_get_15QGeoPathPrivate7m_width(QGeoPathPrivate *self) {
  return self->m_width;
}

//  writes the data member qreal QGeoPathPrivate::m_width
extern "C" Q_DECL_EXPORT
void ritual_set_15QGeoPathPrivate7m_width(
    QGeoPathPrivate *self,
    qreal value) {
  self->m_width = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QGeoPathPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGeoPathPrivate() {
  return new QMetaType(QMetaType::fromType<QGeoPathPrivate>());
}
