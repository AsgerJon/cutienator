//  Written by dev_tooling.RitualGenerator from the records of
//  QtSvg/6.12.0/QtSvg/private/qsvgstyle_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtSvg/private/qtsvgglobal_p.h>
#include <QtSvg/QtSvg>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSvg/private/qsvgstyle_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>

//  A QSvgOpacityStyle that Python can take functions over in. Every QSvgOpacityStyle
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQSvgOpacityStyleCall0)(const void *, QPainter *, const QSvgNode *, QSvgExtraStates *, int *);
typedef void (*CuteQSvgOpacityStyleCall1)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef int (*CuteQSvgOpacityStyleCall2)(const void *, int *);
typedef bool (*CuteQSvgOpacityStyleCall3)(const void *, int *);
class CuteQSvgOpacityStyle : public QSvgOpacityStyle {
public:
  using QSvgOpacityStyle::QSvgOpacityStyle;
  CuteQSvgOpacityStyle(const QSvgOpacityStyle & other) : QSvgOpacityStyle(other) {}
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

  //  void QSvgOpacityStyle::apply(QPainter *p, const QSvgNode *node,
  //      QSvgExtraStates &states)
  void apply(
      QPainter *p,
      const QSvgNode *node,
      QSvgExtraStates &states) override {
    if (taken[0]) {
      int handled = 0;
      CuteQSvgOpacityStyleCall0 call = reinterpret_cast<CuteQSvgOpacityStyleCall0>(taken[0]);
      call(this, p, node, &states, &handled);
      if (handled) return;
    }
    QSvgOpacityStyle::apply(p, node, states);
  }

  //  void QSvgOpacityStyle::revert(QPainter *p, QSvgExtraStates &states)
  void revert(QPainter *p, QSvgExtraStates &states) override {
    if (taken[1]) {
      int handled = 0;
      CuteQSvgOpacityStyleCall1 call = reinterpret_cast<CuteQSvgOpacityStyleCall1>(taken[1]);
      call(this, p, &states, &handled);
      if (handled) return;
    }
    QSvgOpacityStyle::revert(p, states);
  }

  //  Type QSvgOpacityStyle::type() const
  QSvgStyleProperty::Type type() const override {
    if (taken[2]) {
      int handled = 0;
      CuteQSvgOpacityStyleCall2 call = reinterpret_cast<CuteQSvgOpacityStyleCall2>(taken[2]);
      int given = call(this, &handled);
      if (handled) return static_cast<QSvgStyleProperty::Type>(given);
    }
    return QSvgOpacityStyle::type();
  }

  //  bool QSvgOpacityStyle::isDefault() const
  bool isDefault() const override {
    if (taken[3]) {
      int handled = 0;
      CuteQSvgOpacityStyleCall3 call = reinterpret_cast<CuteQSvgOpacityStyleCall3>(taken[3]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return QSvgOpacityStyle::isDefault();
  }
};

//  QSvgOpacityStyle::QSvgOpacityStyle(qreal opacity)
extern "C" Q_DECL_EXPORT
QSvgOpacityStyle *ritual_ZN16QSvgOpacityStyleC1Ed(qreal opacity) {
  return new CuteQSvgOpacityStyle(opacity);
}

//  QSvgOpacityStyle::~QSvgOpacityStyle()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSvgOpacityStyleD1Ev(QSvgOpacityStyle *self) {
  delete self;
}

//  void QSvgOpacityStyle::apply(QPainter *p, const QSvgNode *node,
//      QSvgExtraStates &states)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSvgOpacityStyle5applyEP8QPainterPK8QSvgNodeR15QSvgExtraStates(
    QSvgOpacityStyle *self,
    QPainter *p,
    const QSvgNode *node,
    QSvgExtraStates *states) {
  self->apply(p, node, *states);
}

//  void QSvgOpacityStyle::revert(QPainter *p, QSvgExtraStates &states)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSvgOpacityStyle6revertEP8QPainterR15QSvgExtraStates(
    QSvgOpacityStyle *self,
    QPainter *p,
    QSvgExtraStates *states) {
  self->revert(p, *states);
}

//  Type QSvgOpacityStyle::type() const
extern "C" Q_DECL_EXPORT
QSvgStyleProperty::Type ritual_ZNK16QSvgOpacityStyle4typeEv(
    const QSvgOpacityStyle *self) {
  return self->type();
}

//  qreal QSvgOpacityStyle::opacity() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK16QSvgOpacityStyle7opacityEv(const QSvgOpacityStyle *self) {
  return self->opacity();
}

//  bool QSvgOpacityStyle::isDefault() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK16QSvgOpacityStyle9isDefaultEv(const QSvgOpacityStyle *self) {
  return self->isDefault();
}

//  a Python function taken by a CuteQSvgOpacityStyle, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSvgOpacityStyle(
    QSvgOpacityStyle *self,
    const char *key,
    void *call) {
  return static_cast<CuteQSvgOpacityStyle *>(self)->take(key, call);
}

//  Type QSvgOpacityStyle::type() const
extern "C" Q_DECL_EXPORT
QSvgStyleProperty::Type ritual_own_ZNK16QSvgOpacityStyle4typeEv(
    const QSvgOpacityStyle *self) {
  return self->QSvgOpacityStyle::type();
}

//  bool QSvgOpacityStyle::isDefault() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK16QSvgOpacityStyle9isDefaultEv(
    const QSvgOpacityStyle *self) {
  return self->QSvgOpacityStyle::isDefault();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSvgOpacityStyle::QSvgOpacityStyle(const QSvgOpacityStyle &other)
extern "C" Q_DECL_EXPORT
QSvgOpacityStyle *ritual_ZN16QSvgOpacityStyleC1ERKS_(
    const QSvgOpacityStyle *other) {
  return new CuteQSvgOpacityStyle(*other);
}

//  reads the data member qreal QSvgOpacityStyle::m_opacity
extern "C" Q_DECL_EXPORT
qreal ritual_get_16QSvgOpacityStyle9m_opacity(QSvgOpacityStyle *self) {
  return self->m_opacity;
}

//  writes the data member qreal QSvgOpacityStyle::m_opacity
extern "C" Q_DECL_EXPORT
void ritual_set_16QSvgOpacityStyle9m_opacity(
    QSvgOpacityStyle *self,
    qreal value) {
  self->m_opacity = value;
}

//  reads the data member qreal QSvgOpacityStyle::m_oldOpacity
extern "C" Q_DECL_EXPORT
qreal ritual_get_16QSvgOpacityStyle12m_oldOpacity(QSvgOpacityStyle *self) {
  return self->m_oldOpacity;
}

//  writes the data member qreal QSvgOpacityStyle::m_oldOpacity
extern "C" Q_DECL_EXPORT
void ritual_set_16QSvgOpacityStyle12m_oldOpacity(
    QSvgOpacityStyle *self,
    qreal value) {
  self->m_oldOpacity = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  void QSvgOpacityStyle::apply(QPainter *p, const QSvgNode *node,
//      QSvgExtraStates &states)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN16QSvgOpacityStyle5applyEP8QPainterPK8QSvgNodeR15QSvgExtraStates(
    QSvgOpacityStyle *self,
    QPainter *p,
    const QSvgNode *node,
    QSvgExtraStates *states) {
  self->QSvgOpacityStyle::apply(p, node, *states);
}

//  void QSvgOpacityStyle::revert(QPainter *p, QSvgExtraStates &states)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN16QSvgOpacityStyle6revertEP8QPainterR15QSvgExtraStates(
    QSvgOpacityStyle *self,
    QPainter *p,
    QSvgExtraStates *states) {
  self->QSvgOpacityStyle::revert(p, *states);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSvgOpacityStyle, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSvgOpacityStyle() {
  return new QMetaType(QMetaType::fromType<QSvgOpacityStyle>());
}
