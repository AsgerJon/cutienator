//  Written by dev_tooling.RitualGenerator from the records of
//  QtSvg/6.12.0/QtSvg/private/qsvgstyle_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtSvg/private/qtsvgglobal_p.h>
#include <QtSvg/QtSvg>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSvg/private/qsvgstyle_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qpainterpath.h>
#include <cstring>

//  A QSvgOffsetStyle that Python can take functions over in. Every QSvgOffsetStyle
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQSvgOffsetStyleCall0)(const void *, QPainter *, const QSvgNode *, QSvgExtraStates *, int *);
typedef void (*CuteQSvgOffsetStyleCall1)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef int (*CuteQSvgOffsetStyleCall2)(const void *, int *);
typedef bool (*CuteQSvgOffsetStyleCall3)(const void *, int *);
class CuteQSvgOffsetStyle : public QSvgOffsetStyle {
public:
  using QSvgOffsetStyle::QSvgOffsetStyle;
  CuteQSvgOffsetStyle(const QSvgOffsetStyle & other) : QSvgOffsetStyle(other) {}
  void *taken[4] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN17QSvgStyleProperty5applyEP8QPainterPK8QSvgNodeR15QSvgExtraStates")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QSvgStyleProperty6revertEP8QPainterR15QSvgExtraStates")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK17QSvgStyleProperty4typeEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK17QSvgStyleProperty9isDefaultEv")) {
      taken[3] = call;
      return true;
    }
    return false;
  }

  //  void QSvgOffsetStyle::apply(QPainter *p, const QSvgNode *node,
  //      QSvgExtraStates &states)
  void apply(
      QPainter *p,
      const QSvgNode *node,
      QSvgExtraStates &states) override {
    if (taken[0]) {
      int handled = 0;
      CuteQSvgOffsetStyleCall0 call = reinterpret_cast<CuteQSvgOffsetStyleCall0>(taken[0]);
      call(this, p, node, &states, &handled);
      if (handled) return;
    }
    QSvgOffsetStyle::apply(p, node, states);
  }

  //  void QSvgOffsetStyle::revert(QPainter *p, QSvgExtraStates &states)
  void revert(QPainter *p, QSvgExtraStates &states) override {
    if (taken[1]) {
      int handled = 0;
      CuteQSvgOffsetStyleCall1 call = reinterpret_cast<CuteQSvgOffsetStyleCall1>(taken[1]);
      call(this, p, &states, &handled);
      if (handled) return;
    }
    QSvgOffsetStyle::revert(p, states);
  }

  //  Type QSvgOffsetStyle::type() const
  QSvgStyleProperty::Type type() const override {
    if (taken[2]) {
      int handled = 0;
      CuteQSvgOffsetStyleCall2 call = reinterpret_cast<CuteQSvgOffsetStyleCall2>(taken[2]);
      int given = call(this, &handled);
      if (handled) return static_cast<QSvgStyleProperty::Type>(given);
    }
    return QSvgOffsetStyle::type();
  }

  //  bool QSvgStyleProperty::isDefault() const
  bool isDefault() const override {
    if (taken[3]) {
      int handled = 0;
      CuteQSvgOffsetStyleCall3 call = reinterpret_cast<CuteQSvgOffsetStyleCall3>(taken[3]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return QSvgStyleProperty::isDefault();
  }
};

//  QSvgOffsetStyle::QSvgOffsetStyle()
extern "C" Q_DECL_EXPORT
QSvgOffsetStyle *ritual_ZN15QSvgOffsetStyleC1Ev() {
  return new CuteQSvgOffsetStyle();
}

//  QSvgOffsetStyle::~QSvgOffsetStyle()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QSvgOffsetStyleD1Ev(QSvgOffsetStyle *self) {
  delete self;
}

//  void QSvgOffsetStyle::apply(QPainter *p, const QSvgNode *node,
//      QSvgExtraStates &states)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QSvgOffsetStyle5applyEP8QPainterPK8QSvgNodeR15QSvgExtraStates(
    QSvgOffsetStyle *self,
    QPainter *p,
    const QSvgNode *node,
    QSvgExtraStates *states) {
  self->apply(p, node, *states);
}

//  void QSvgOffsetStyle::revert(QPainter *p, QSvgExtraStates &states)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QSvgOffsetStyle6revertEP8QPainterR15QSvgExtraStates(
    QSvgOffsetStyle *self,
    QPainter *p,
    QSvgExtraStates *states) {
  self->revert(p, *states);
}

//  Type QSvgOffsetStyle::type() const
extern "C" Q_DECL_EXPORT
QSvgStyleProperty::Type ritual_ZNK15QSvgOffsetStyle4typeEv(
    const QSvgOffsetStyle *self) {
  return self->type();
}

//  void QSvgOffsetStyle::setPath(const QPainterPath &path)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QSvgOffsetStyle7setPathERK12QPainterPath(
    QSvgOffsetStyle *self,
    const QPainterPath *path) {
  self->setPath(*path);
}

//  const QPainterPath &QSvgOffsetStyle::path() const
extern "C" Q_DECL_EXPORT
QPainterPath *ritual_ZNK15QSvgOffsetStyle4pathEv(
    const QSvgOffsetStyle *self) {
  return new QPainterPath(self->path());
}

//  void QSvgOffsetStyle::setRotateAngle(qreal angle)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QSvgOffsetStyle14setRotateAngleEd(
    QSvgOffsetStyle *self,
    qreal angle) {
  self->setRotateAngle(angle);
}

//  qreal QSvgOffsetStyle::rotateAngle() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK15QSvgOffsetStyle11rotateAngleEv(
    const QSvgOffsetStyle *self) {
  return self->rotateAngle();
}

//  void QSvgOffsetStyle::setRotateType(QtSvg::OffsetRotateType type)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QSvgOffsetStyle13setRotateTypeEN5QtSvg16OffsetRotateTypeE(
    QSvgOffsetStyle *self,
    QtSvg::OffsetRotateType type) {
  self->setRotateType(type);
}

//  QtSvg::OffsetRotateType QSvgOffsetStyle::rotateType() const
extern "C" Q_DECL_EXPORT
QtSvg::OffsetRotateType ritual_ZNK15QSvgOffsetStyle10rotateTypeEv(
    const QSvgOffsetStyle *self) {
  return self->rotateType();
}

//  void QSvgOffsetStyle::setDistance(qreal distance)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QSvgOffsetStyle11setDistanceEd(
    QSvgOffsetStyle *self,
    qreal distance) {
  self->setDistance(distance);
}

//  qreal QSvgOffsetStyle::distance() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK15QSvgOffsetStyle8distanceEv(const QSvgOffsetStyle *self) {
  return self->distance();
}

//  a Python function taken by a CuteQSvgOffsetStyle, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSvgOffsetStyle(
    QSvgOffsetStyle *self,
    const char *key,
    void *call) {
  return static_cast<CuteQSvgOffsetStyle *>(self)->take(key, call);
}

//  Type QSvgOffsetStyle::type() const
extern "C" Q_DECL_EXPORT
QSvgStyleProperty::Type ritual_own_ZNK15QSvgOffsetStyle4typeEv(
    const QSvgOffsetStyle *self) {
  return self->QSvgOffsetStyle::type();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSvgOffsetStyle::QSvgOffsetStyle(const QSvgOffsetStyle &other)
extern "C" Q_DECL_EXPORT
QSvgOffsetStyle *ritual_ZN15QSvgOffsetStyleC1ERKS_(
    const QSvgOffsetStyle *other) {
  return new CuteQSvgOffsetStyle(*other);
}

//  reads the data member QPainterPath QSvgOffsetStyle::m_path
extern "C" Q_DECL_EXPORT
QPainterPath *ritual_get_15QSvgOffsetStyle6m_path(QSvgOffsetStyle *self) {
  return &self->m_path;
}

//  writes the data member QPainterPath QSvgOffsetStyle::m_path
extern "C" Q_DECL_EXPORT
void ritual_set_15QSvgOffsetStyle6m_path(
    QSvgOffsetStyle *self,
    const QPainterPath *value) {
  self->m_path = *value;
}

//  reads the data member qreal QSvgOffsetStyle::m_distance
extern "C" Q_DECL_EXPORT
qreal ritual_get_15QSvgOffsetStyle10m_distance(QSvgOffsetStyle *self) {
  return self->m_distance;
}

//  writes the data member qreal QSvgOffsetStyle::m_distance
extern "C" Q_DECL_EXPORT
void ritual_set_15QSvgOffsetStyle10m_distance(
    QSvgOffsetStyle *self,
    qreal value) {
  self->m_distance = value;
}

//  reads the data member qreal QSvgOffsetStyle::m_rotateAngle
extern "C" Q_DECL_EXPORT
qreal ritual_get_15QSvgOffsetStyle13m_rotateAngle(QSvgOffsetStyle *self) {
  return self->m_rotateAngle;
}

//  writes the data member qreal QSvgOffsetStyle::m_rotateAngle
extern "C" Q_DECL_EXPORT
void ritual_set_15QSvgOffsetStyle13m_rotateAngle(
    QSvgOffsetStyle *self,
    qreal value) {
  self->m_rotateAngle = value;
}

//  reads the data member QtSvg::OffsetRotateType
//      QSvgOffsetStyle::m_rotateType
extern "C" Q_DECL_EXPORT
QtSvg::OffsetRotateType ritual_get_15QSvgOffsetStyle12m_rotateType(
    QSvgOffsetStyle *self) {
  return self->m_rotateType;
}

//  writes the data member QtSvg::OffsetRotateType
//      QSvgOffsetStyle::m_rotateType
extern "C" Q_DECL_EXPORT
void ritual_set_15QSvgOffsetStyle12m_rotateType(
    QSvgOffsetStyle *self,
    QtSvg::OffsetRotateType value) {
  self->m_rotateType = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  void QSvgOffsetStyle::apply(QPainter *p, const QSvgNode *node,
//      QSvgExtraStates &states)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN15QSvgOffsetStyle5applyEP8QPainterPK8QSvgNodeR15QSvgExtraStates(
    QSvgOffsetStyle *self,
    QPainter *p,
    const QSvgNode *node,
    QSvgExtraStates *states) {
  self->QSvgOffsetStyle::apply(p, node, *states);
}

//  void QSvgOffsetStyle::revert(QPainter *p, QSvgExtraStates &states)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN15QSvgOffsetStyle6revertEP8QPainterR15QSvgExtraStates(
    QSvgOffsetStyle *self,
    QPainter *p,
    QSvgExtraStates *states) {
  self->QSvgOffsetStyle::revert(p, *states);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSvgOffsetStyle, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSvgOffsetStyle() {
  return new QMetaType(QMetaType::fromType<QSvgOffsetStyle>());
}
