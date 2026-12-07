//  Written by dev_tooling.RitualGenerator from the records of
//  QtSvg/6.12.0/QtSvg/private/qsvgstyle_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtSvg/private/qtsvgglobal_p.h>
#include <QtSvg/QtSvg>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSvg/private/qsvgstyle_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qbrush.h>
#include <cstring>

//  A QSvgViewportFillStyle that Python can take functions over in. Every QSvgViewportFillStyle
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQSvgViewportFillStyleCall0)(const void *, QPainter *, const QSvgNode *, QSvgExtraStates *, int *);
typedef void (*CuteQSvgViewportFillStyleCall1)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef int (*CuteQSvgViewportFillStyleCall2)(const void *, int *);
typedef bool (*CuteQSvgViewportFillStyleCall3)(const void *, int *);
class CuteQSvgViewportFillStyle : public QSvgViewportFillStyle {
public:
  using QSvgViewportFillStyle::QSvgViewportFillStyle;
  CuteQSvgViewportFillStyle(const QSvgViewportFillStyle & other) : QSvgViewportFillStyle(other) {}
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

  //  void QSvgViewportFillStyle::apply(QPainter *p, const QSvgNode *node,
  //      QSvgExtraStates &states)
  void apply(
      QPainter *p,
      const QSvgNode *node,
      QSvgExtraStates &states) override {
    if (taken[0]) {
      int handled = 0;
      CuteQSvgViewportFillStyleCall0 call = reinterpret_cast<CuteQSvgViewportFillStyleCall0>(taken[0]);
      call(this, p, node, &states, &handled);
      if (handled) return;
    }
    QSvgViewportFillStyle::apply(p, node, states);
  }

  //  void QSvgViewportFillStyle::revert(QPainter *p, QSvgExtraStates
  //      &states)
  void revert(QPainter *p, QSvgExtraStates &states) override {
    if (taken[1]) {
      int handled = 0;
      CuteQSvgViewportFillStyleCall1 call = reinterpret_cast<CuteQSvgViewportFillStyleCall1>(taken[1]);
      call(this, p, &states, &handled);
      if (handled) return;
    }
    QSvgViewportFillStyle::revert(p, states);
  }

  //  Type QSvgViewportFillStyle::type() const
  QSvgStyleProperty::Type type() const override {
    if (taken[2]) {
      int handled = 0;
      CuteQSvgViewportFillStyleCall2 call = reinterpret_cast<CuteQSvgViewportFillStyleCall2>(taken[2]);
      int given = call(this, &handled);
      if (handled) return static_cast<QSvgStyleProperty::Type>(given);
    }
    return QSvgViewportFillStyle::type();
  }

  //  bool QSvgStyleProperty::isDefault() const
  bool isDefault() const override {
    if (taken[3]) {
      int handled = 0;
      CuteQSvgViewportFillStyleCall3 call = reinterpret_cast<CuteQSvgViewportFillStyleCall3>(taken[3]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return QSvgStyleProperty::isDefault();
  }
};

//  QSvgViewportFillStyle::QSvgViewportFillStyle(const QBrush &brush)
extern "C" Q_DECL_EXPORT
QSvgViewportFillStyle *ritual_ZN21QSvgViewportFillStyleC1ERK6QBrush(
    const QBrush *brush) {
  return new CuteQSvgViewportFillStyle(*brush);
}

//  QSvgViewportFillStyle::~QSvgViewportFillStyle()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QSvgViewportFillStyleD1Ev(QSvgViewportFillStyle *self) {
  delete self;
}

//  void QSvgViewportFillStyle::apply(QPainter *p, const QSvgNode *node,
//      QSvgExtraStates &states)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QSvgViewportFillStyle5applyEP8QPainterPK8QSvgNodeR15QSvgExtraStates(
    QSvgViewportFillStyle *self,
    QPainter *p,
    const QSvgNode *node,
    QSvgExtraStates *states) {
  self->apply(p, node, *states);
}

//  void QSvgViewportFillStyle::revert(QPainter *p, QSvgExtraStates &states)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QSvgViewportFillStyle6revertEP8QPainterR15QSvgExtraStates(
    QSvgViewportFillStyle *self,
    QPainter *p,
    QSvgExtraStates *states) {
  self->revert(p, *states);
}

//  Type QSvgViewportFillStyle::type() const
extern "C" Q_DECL_EXPORT
QSvgStyleProperty::Type ritual_ZNK21QSvgViewportFillStyle4typeEv(
    const QSvgViewportFillStyle *self) {
  return self->type();
}

//  const QBrush &QSvgViewportFillStyle::qbrush() const
extern "C" Q_DECL_EXPORT
QBrush *ritual_ZNK21QSvgViewportFillStyle6qbrushEv(
    const QSvgViewportFillStyle *self) {
  return new QBrush(self->qbrush());
}

//  a Python function taken by a CuteQSvgViewportFillStyle, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSvgViewportFillStyle(
    QSvgViewportFillStyle *self,
    const char *key,
    void *call) {
  return static_cast<CuteQSvgViewportFillStyle *>(self)->take(key, call);
}

//  Type QSvgViewportFillStyle::type() const
extern "C" Q_DECL_EXPORT
QSvgStyleProperty::Type ritual_own_ZNK21QSvgViewportFillStyle4typeEv(
    const QSvgViewportFillStyle *self) {
  return self->QSvgViewportFillStyle::type();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSvgViewportFillStyle::QSvgViewportFillStyle(const QSvgViewportFillStyle
//      &other)
extern "C" Q_DECL_EXPORT
QSvgViewportFillStyle *ritual_ZN21QSvgViewportFillStyleC1ERKS_(
    const QSvgViewportFillStyle *other) {
  return new CuteQSvgViewportFillStyle(*other);
}

//  reads the data member QBrush QSvgViewportFillStyle::m_viewportFill
extern "C" Q_DECL_EXPORT
QBrush *ritual_get_21QSvgViewportFillStyle14m_viewportFill(
    QSvgViewportFillStyle *self) {
  return &self->m_viewportFill;
}

//  writes the data member QBrush QSvgViewportFillStyle::m_viewportFill
extern "C" Q_DECL_EXPORT
void ritual_set_21QSvgViewportFillStyle14m_viewportFill(
    QSvgViewportFillStyle *self,
    const QBrush *value) {
  self->m_viewportFill = *value;
}

//  reads the data member QBrush QSvgViewportFillStyle::m_oldFill
extern "C" Q_DECL_EXPORT
QBrush *ritual_get_21QSvgViewportFillStyle9m_oldFill(
    QSvgViewportFillStyle *self) {
  return &self->m_oldFill;
}

//  writes the data member QBrush QSvgViewportFillStyle::m_oldFill
extern "C" Q_DECL_EXPORT
void ritual_set_21QSvgViewportFillStyle9m_oldFill(
    QSvgViewportFillStyle *self,
    const QBrush *value) {
  self->m_oldFill = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  void QSvgViewportFillStyle::apply(QPainter *p, const QSvgNode *node,
//      QSvgExtraStates &states)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN21QSvgViewportFillStyle5applyEP8QPainterPK8QSvgNodeR15QSvgExtraStates(
    QSvgViewportFillStyle *self,
    QPainter *p,
    const QSvgNode *node,
    QSvgExtraStates *states) {
  self->QSvgViewportFillStyle::apply(p, node, *states);
}

//  void QSvgViewportFillStyle::revert(QPainter *p, QSvgExtraStates &states)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN21QSvgViewportFillStyle6revertEP8QPainterR15QSvgExtraStates(
    QSvgViewportFillStyle *self,
    QPainter *p,
    QSvgExtraStates *states) {
  self->QSvgViewportFillStyle::revert(p, *states);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSvgViewportFillStyle, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSvgViewportFillStyle() {
  return new QMetaType(QMetaType::fromType<QSvgViewportFillStyle>());
}
