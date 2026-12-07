//  Written by dev_tooling.RitualGenerator from the records of
//  QtSvg/6.12.0/QtSvg/private/qsvgstyle_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtSvg/private/qtsvgglobal_p.h>
#include <QtSvg/QtSvg>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSvg/private/qsvgstyle_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qtransform.h>
#include <cstring>

//  A QSvgTransformStyle that Python can take functions over in. Every QSvgTransformStyle
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQSvgTransformStyleCall0)(const void *, QPainter *, const QSvgNode *, QSvgExtraStates *, int *);
typedef void (*CuteQSvgTransformStyleCall1)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef int (*CuteQSvgTransformStyleCall2)(const void *, int *);
typedef bool (*CuteQSvgTransformStyleCall3)(const void *, int *);
class CuteQSvgTransformStyle : public QSvgTransformStyle {
public:
  using QSvgTransformStyle::QSvgTransformStyle;
  CuteQSvgTransformStyle(const QSvgTransformStyle & other) : QSvgTransformStyle(other) {}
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

  //  void QSvgTransformStyle::apply(QPainter *p, const QSvgNode *node,
  //      QSvgExtraStates &states)
  void apply(
      QPainter *p,
      const QSvgNode *node,
      QSvgExtraStates &states) override {
    if (taken[0]) {
      int handled = 0;
      CuteQSvgTransformStyleCall0 call = reinterpret_cast<CuteQSvgTransformStyleCall0>(taken[0]);
      call(this, p, node, &states, &handled);
      if (handled) return;
    }
    QSvgTransformStyle::apply(p, node, states);
  }

  //  void QSvgTransformStyle::revert(QPainter *p, QSvgExtraStates &states)
  void revert(QPainter *p, QSvgExtraStates &states) override {
    if (taken[1]) {
      int handled = 0;
      CuteQSvgTransformStyleCall1 call = reinterpret_cast<CuteQSvgTransformStyleCall1>(taken[1]);
      call(this, p, &states, &handled);
      if (handled) return;
    }
    QSvgTransformStyle::revert(p, states);
  }

  //  Type QSvgTransformStyle::type() const
  QSvgStyleProperty::Type type() const override {
    if (taken[2]) {
      int handled = 0;
      CuteQSvgTransformStyleCall2 call = reinterpret_cast<CuteQSvgTransformStyleCall2>(taken[2]);
      int given = call(this, &handled);
      if (handled) return static_cast<QSvgStyleProperty::Type>(given);
    }
    return QSvgTransformStyle::type();
  }

  //  bool QSvgTransformStyle::isDefault() const
  bool isDefault() const override {
    if (taken[3]) {
      int handled = 0;
      CuteQSvgTransformStyleCall3 call = reinterpret_cast<CuteQSvgTransformStyleCall3>(taken[3]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return QSvgTransformStyle::isDefault();
  }
};

//  QSvgTransformStyle::QSvgTransformStyle(const QTransform &transform)
extern "C" Q_DECL_EXPORT
QSvgTransformStyle *ritual_ZN18QSvgTransformStyleC1ERK10QTransform(
    const QTransform *transform) {
  return new CuteQSvgTransformStyle(*transform);
}

//  QSvgTransformStyle::~QSvgTransformStyle()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QSvgTransformStyleD1Ev(QSvgTransformStyle *self) {
  delete self;
}

//  void QSvgTransformStyle::apply(QPainter *p, const QSvgNode *node,
//      QSvgExtraStates &states)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QSvgTransformStyle5applyEP8QPainterPK8QSvgNodeR15QSvgExtraStates(
    QSvgTransformStyle *self,
    QPainter *p,
    const QSvgNode *node,
    QSvgExtraStates *states) {
  self->apply(p, node, *states);
}

//  void QSvgTransformStyle::revert(QPainter *p, QSvgExtraStates &states)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QSvgTransformStyle6revertEP8QPainterR15QSvgExtraStates(
    QSvgTransformStyle *self,
    QPainter *p,
    QSvgExtraStates *states) {
  self->revert(p, *states);
}

//  Type QSvgTransformStyle::type() const
extern "C" Q_DECL_EXPORT
QSvgStyleProperty::Type ritual_ZNK18QSvgTransformStyle4typeEv(
    const QSvgTransformStyle *self) {
  return self->type();
}

//  const QTransform &QSvgTransformStyle::qtransform() const
extern "C" Q_DECL_EXPORT
QTransform *ritual_ZNK18QSvgTransformStyle10qtransformEv(
    const QSvgTransformStyle *self) {
  return new QTransform(self->qtransform());
}

//  bool QSvgTransformStyle::isDefault() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QSvgTransformStyle9isDefaultEv(
    const QSvgTransformStyle *self) {
  return self->isDefault();
}

//  a Python function taken by a CuteQSvgTransformStyle, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSvgTransformStyle(
    QSvgTransformStyle *self,
    const char *key,
    void *call) {
  return static_cast<CuteQSvgTransformStyle *>(self)->take(key, call);
}

//  Type QSvgTransformStyle::type() const
extern "C" Q_DECL_EXPORT
QSvgStyleProperty::Type ritual_own_ZNK18QSvgTransformStyle4typeEv(
    const QSvgTransformStyle *self) {
  return self->QSvgTransformStyle::type();
}

//  bool QSvgTransformStyle::isDefault() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK18QSvgTransformStyle9isDefaultEv(
    const QSvgTransformStyle *self) {
  return self->QSvgTransformStyle::isDefault();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSvgTransformStyle::QSvgTransformStyle(const QSvgTransformStyle &other)
extern "C" Q_DECL_EXPORT
QSvgTransformStyle *ritual_ZN18QSvgTransformStyleC1ERKS_(
    const QSvgTransformStyle *other) {
  return new CuteQSvgTransformStyle(*other);
}

//  reads the data member QTransform QSvgTransformStyle::m_transform
extern "C" Q_DECL_EXPORT
QTransform *ritual_get_18QSvgTransformStyle11m_transform(
    QSvgTransformStyle *self) {
  return &self->m_transform;
}

//  writes the data member QTransform QSvgTransformStyle::m_transform
extern "C" Q_DECL_EXPORT
void ritual_set_18QSvgTransformStyle11m_transform(
    QSvgTransformStyle *self,
    const QTransform *value) {
  self->m_transform = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  void QSvgTransformStyle::apply(QPainter *p, const QSvgNode *node,
//      QSvgExtraStates &states)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18QSvgTransformStyle5applyEP8QPainterPK8QSvgNodeR15QSvgExtraStates(
    QSvgTransformStyle *self,
    QPainter *p,
    const QSvgNode *node,
    QSvgExtraStates *states) {
  self->QSvgTransformStyle::apply(p, node, *states);
}

//  void QSvgTransformStyle::revert(QPainter *p, QSvgExtraStates &states)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18QSvgTransformStyle6revertEP8QPainterR15QSvgExtraStates(
    QSvgTransformStyle *self,
    QPainter *p,
    QSvgExtraStates *states) {
  self->QSvgTransformStyle::revert(p, *states);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSvgTransformStyle, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSvgTransformStyle() {
  return new QMetaType(QMetaType::fromType<QSvgTransformStyle>());
}
