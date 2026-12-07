//  Written by dev_tooling.RitualGenerator from the records of
//  QtSvg/6.12.0/QtSvg/private/qsvgstyle_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtSvg/private/qtsvgglobal_p.h>
#include <QtSvg/QtSvg>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSvg/private/qsvgstyle_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>

//  A QSvgCompOpStyle that Python can take functions over in. Every QSvgCompOpStyle
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQSvgCompOpStyleCall0)(const void *, QPainter *, const QSvgNode *, QSvgExtraStates *, int *);
typedef void (*CuteQSvgCompOpStyleCall1)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef int (*CuteQSvgCompOpStyleCall2)(const void *, int *);
typedef bool (*CuteQSvgCompOpStyleCall3)(const void *, int *);
class CuteQSvgCompOpStyle : public QSvgCompOpStyle {
public:
  using QSvgCompOpStyle::QSvgCompOpStyle;
  CuteQSvgCompOpStyle(const QSvgCompOpStyle & other) : QSvgCompOpStyle(other) {}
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

  //  void QSvgCompOpStyle::apply(QPainter *p, const QSvgNode *node,
  //      QSvgExtraStates &states)
  void apply(
      QPainter *p,
      const QSvgNode *node,
      QSvgExtraStates &states) override {
    if (taken[0]) {
      int handled = 0;
      CuteQSvgCompOpStyleCall0 call = reinterpret_cast<CuteQSvgCompOpStyleCall0>(taken[0]);
      call(this, p, node, &states, &handled);
      if (handled) return;
    }
    QSvgCompOpStyle::apply(p, node, states);
  }

  //  void QSvgCompOpStyle::revert(QPainter *p, QSvgExtraStates &states)
  void revert(QPainter *p, QSvgExtraStates &states) override {
    if (taken[1]) {
      int handled = 0;
      CuteQSvgCompOpStyleCall1 call = reinterpret_cast<CuteQSvgCompOpStyleCall1>(taken[1]);
      call(this, p, &states, &handled);
      if (handled) return;
    }
    QSvgCompOpStyle::revert(p, states);
  }

  //  Type QSvgCompOpStyle::type() const
  QSvgStyleProperty::Type type() const override {
    if (taken[2]) {
      int handled = 0;
      CuteQSvgCompOpStyleCall2 call = reinterpret_cast<CuteQSvgCompOpStyleCall2>(taken[2]);
      int given = call(this, &handled);
      if (handled) return static_cast<QSvgStyleProperty::Type>(given);
    }
    return QSvgCompOpStyle::type();
  }

  //  bool QSvgStyleProperty::isDefault() const
  bool isDefault() const override {
    if (taken[3]) {
      int handled = 0;
      CuteQSvgCompOpStyleCall3 call = reinterpret_cast<CuteQSvgCompOpStyleCall3>(taken[3]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return QSvgStyleProperty::isDefault();
  }
};

//  QSvgCompOpStyle::QSvgCompOpStyle(QPainter::CompositionMode mode)
extern "C" Q_DECL_EXPORT
QSvgCompOpStyle *ritual_ZN15QSvgCompOpStyleC1EN8QPainter15CompositionModeE(
    QPainter::CompositionMode mode) {
  return new CuteQSvgCompOpStyle(mode);
}

//  QSvgCompOpStyle::~QSvgCompOpStyle()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QSvgCompOpStyleD1Ev(QSvgCompOpStyle *self) {
  delete self;
}

//  void QSvgCompOpStyle::apply(QPainter *p, const QSvgNode *node,
//      QSvgExtraStates &states)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QSvgCompOpStyle5applyEP8QPainterPK8QSvgNodeR15QSvgExtraStates(
    QSvgCompOpStyle *self,
    QPainter *p,
    const QSvgNode *node,
    QSvgExtraStates *states) {
  self->apply(p, node, *states);
}

//  void QSvgCompOpStyle::revert(QPainter *p, QSvgExtraStates &states)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QSvgCompOpStyle6revertEP8QPainterR15QSvgExtraStates(
    QSvgCompOpStyle *self,
    QPainter *p,
    QSvgExtraStates *states) {
  self->revert(p, *states);
}

//  Type QSvgCompOpStyle::type() const
extern "C" Q_DECL_EXPORT
QSvgStyleProperty::Type ritual_ZNK15QSvgCompOpStyle4typeEv(
    const QSvgCompOpStyle *self) {
  return self->type();
}

//  const QPainter::CompositionMode &QSvgCompOpStyle::compOp() const
extern "C" Q_DECL_EXPORT
const QPainter::CompositionMode *ritual_ZNK15QSvgCompOpStyle6compOpEv(
    const QSvgCompOpStyle *self) {
  return &(self->compOp());
}

//  a Python function taken by a CuteQSvgCompOpStyle, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSvgCompOpStyle(
    QSvgCompOpStyle *self,
    const char *key,
    void *call) {
  return static_cast<CuteQSvgCompOpStyle *>(self)->take(key, call);
}

//  Type QSvgCompOpStyle::type() const
extern "C" Q_DECL_EXPORT
QSvgStyleProperty::Type ritual_own_ZNK15QSvgCompOpStyle4typeEv(
    const QSvgCompOpStyle *self) {
  return self->QSvgCompOpStyle::type();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSvgCompOpStyle::QSvgCompOpStyle(const QSvgCompOpStyle &other)
extern "C" Q_DECL_EXPORT
QSvgCompOpStyle *ritual_ZN15QSvgCompOpStyleC1ERKS_(
    const QSvgCompOpStyle *other) {
  return new CuteQSvgCompOpStyle(*other);
}

//  reads the data member QPainter::CompositionMode QSvgCompOpStyle::m_mode
extern "C" Q_DECL_EXPORT
QPainter::CompositionMode ritual_get_15QSvgCompOpStyle6m_mode(
    QSvgCompOpStyle *self) {
  return self->m_mode;
}

//  writes the data member QPainter::CompositionMode QSvgCompOpStyle::m_mode
extern "C" Q_DECL_EXPORT
void ritual_set_15QSvgCompOpStyle6m_mode(
    QSvgCompOpStyle *self,
    QPainter::CompositionMode value) {
  self->m_mode = value;
}

//  reads the data member QPainter::CompositionMode
//      QSvgCompOpStyle::m_oldMode
extern "C" Q_DECL_EXPORT
QPainter::CompositionMode ritual_get_15QSvgCompOpStyle9m_oldMode(
    QSvgCompOpStyle *self) {
  return self->m_oldMode;
}

//  writes the data member QPainter::CompositionMode
//      QSvgCompOpStyle::m_oldMode
extern "C" Q_DECL_EXPORT
void ritual_set_15QSvgCompOpStyle9m_oldMode(
    QSvgCompOpStyle *self,
    QPainter::CompositionMode value) {
  self->m_oldMode = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  void QSvgCompOpStyle::apply(QPainter *p, const QSvgNode *node,
//      QSvgExtraStates &states)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN15QSvgCompOpStyle5applyEP8QPainterPK8QSvgNodeR15QSvgExtraStates(
    QSvgCompOpStyle *self,
    QPainter *p,
    const QSvgNode *node,
    QSvgExtraStates *states) {
  self->QSvgCompOpStyle::apply(p, node, *states);
}

//  void QSvgCompOpStyle::revert(QPainter *p, QSvgExtraStates &states)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN15QSvgCompOpStyle6revertEP8QPainterR15QSvgExtraStates(
    QSvgCompOpStyle *self,
    QPainter *p,
    QSvgExtraStates *states) {
  self->QSvgCompOpStyle::revert(p, *states);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSvgCompOpStyle, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSvgCompOpStyle() {
  return new QMetaType(QMetaType::fromType<QSvgCompOpStyle>());
}
