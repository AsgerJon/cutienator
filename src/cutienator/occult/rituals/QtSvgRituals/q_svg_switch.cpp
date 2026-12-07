//  Written by dev_tooling.RitualGenerator from the records of
//  QtSvg/6.12.0/QtSvg/private/qsvgstructure_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtSvg/private/qtsvgglobal_p.h>
#include <QtSvg/QtSvg>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSvg/private/qsvgstructure_p.h>
#include <QtSvg/private/qsvgstyle_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>

//  A QSvgSwitch that Python can take functions over in. Every QSvgSwitch
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQSvgSwitchCall0)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef int (*CuteQSvgSwitchCall1)(const void *, int *);
typedef const QRectF * (*CuteQSvgSwitchCall2)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef const QRectF * (*CuteQSvgSwitchCall3)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef bool (*CuteQSvgSwitchCall4)(const void *, const QPainter *, const QSvgExtraStates *, int *);
typedef const QRectF * (*CuteQSvgSwitchCall5)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef const QRectF * (*CuteQSvgSwitchCall6)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef bool (*CuteQSvgSwitchCall7)(const void *, int *);
typedef bool (*CuteQSvgSwitchCall8)(const void *, QPainter *, QSvgExtraStates *, int *);
class CuteQSvgSwitch : public QSvgSwitch {
public:
  using QSvgSwitch::QSvgSwitch;
  void *taken[9] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN8QSvgNode11drawCommandEP8QPainterR15QSvgExtraStates")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode4typeEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode14internalBoundsEP8QPainterR15QSvgExtraStates")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode23decoratedInternalBoundsEP8QPainterR15QSvgExtraStates")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode18separateFillStrokeEPK8QPainterRK15QSvgExtraStates")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode18internalFastBoundsEP8QPainterR15QSvgExtraStates")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode15decoratedBoundsEP8QPainterR15QSvgExtraStates")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode22requiresGroupRenderingEv")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode14shouldDrawNodeEP8QPainterR15QSvgExtraStates")) {
      taken[8] = call;
      return true;
    }
    return false;
  }

  //  void QSvgSwitch::drawCommand(QPainter *p, QSvgExtraStates &states)
  void drawCommand(QPainter *p, QSvgExtraStates &states) override {
    if (taken[0]) {
      int handled = 0;
      CuteQSvgSwitchCall0 call = reinterpret_cast<CuteQSvgSwitchCall0>(taken[0]);
      call(this, p, &states, &handled);
      if (handled) return;
    }
    QSvgSwitch::drawCommand(p, states);
  }

  //  Type QSvgSwitch::type() const
  QSvgNode::Type type() const override {
    if (taken[1]) {
      int handled = 0;
      CuteQSvgSwitchCall1 call = reinterpret_cast<CuteQSvgSwitchCall1>(taken[1]);
      int given = call(this, &handled);
      if (handled) return static_cast<QSvgNode::Type>(given);
    }
    return QSvgSwitch::type();
  }

  //  QRectF QSvgStructureNode::internalBounds(QPainter *p, QSvgExtraStates
  //      &states) const
  QRectF internalBounds(
      QPainter *p,
      QSvgExtraStates &states) const override {
    if (taken[2]) {
      int handled = 0;
      CuteQSvgSwitchCall2 call = reinterpret_cast<CuteQSvgSwitchCall2>(taken[2]);
      const QRectF * given = call(this, p, &states, &handled);
      if (handled && given) return *given;
    }
    return QSvgStructureNode::internalBounds(p, states);
  }

  //  QRectF QSvgStructureNode::decoratedInternalBounds(QPainter *p,
  //      QSvgExtraStates &states) const
  QRectF decoratedInternalBounds(
      QPainter *p,
      QSvgExtraStates &states) const override {
    if (taken[3]) {
      int handled = 0;
      CuteQSvgSwitchCall3 call = reinterpret_cast<CuteQSvgSwitchCall3>(taken[3]);
      const QRectF * given = call(this, p, &states, &handled);
      if (handled && given) return *given;
    }
    return QSvgStructureNode::decoratedInternalBounds(p, states);
  }

  //  bool QSvgNode::separateFillStroke(const QPainter *a0, const
  //      QSvgExtraStates &a1) const
  bool separateFillStroke(
      const QPainter *a0,
      const QSvgExtraStates &a1) const override {
    if (taken[4]) {
      int handled = 0;
      CuteQSvgSwitchCall4 call = reinterpret_cast<CuteQSvgSwitchCall4>(taken[4]);
      bool given = call(this, a0, &a1, &handled);
      if (handled) return given;
    }
    return QSvgNode::separateFillStroke(a0, a1);
  }

  //  QRectF QSvgNode::internalFastBounds(QPainter *p, QSvgExtraStates
  //      &states) const
  QRectF internalFastBounds(
      QPainter *p,
      QSvgExtraStates &states) const override {
    if (taken[5]) {
      int handled = 0;
      CuteQSvgSwitchCall5 call = reinterpret_cast<CuteQSvgSwitchCall5>(taken[5]);
      const QRectF * given = call(this, p, &states, &handled);
      if (handled && given) return *given;
    }
    return QSvgNode::internalFastBounds(p, states);
  }

  //  QRectF QSvgNode::decoratedBounds(QPainter *p, QSvgExtraStates
  //      &states) const
  QRectF decoratedBounds(
      QPainter *p,
      QSvgExtraStates &states) const override {
    if (taken[6]) {
      int handled = 0;
      CuteQSvgSwitchCall6 call = reinterpret_cast<CuteQSvgSwitchCall6>(taken[6]);
      const QRectF * given = call(this, p, &states, &handled);
      if (handled && given) return *given;
    }
    return QSvgNode::decoratedBounds(p, states);
  }

  //  bool QSvgNode::requiresGroupRendering() const
  bool requiresGroupRendering() const override {
    if (taken[7]) {
      int handled = 0;
      CuteQSvgSwitchCall7 call = reinterpret_cast<CuteQSvgSwitchCall7>(taken[7]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return QSvgNode::requiresGroupRendering();
  }

  //  bool QSvgNode::shouldDrawNode(QPainter *p, QSvgExtraStates &states)
  //      const
  bool shouldDrawNode(QPainter *p, QSvgExtraStates &states) const override {
    if (taken[8]) {
      int handled = 0;
      CuteQSvgSwitchCall8 call = reinterpret_cast<CuteQSvgSwitchCall8>(taken[8]);
      bool given = call(this, p, &states, &handled);
      if (handled) return given;
    }
    return QSvgNode::shouldDrawNode(p, states);
  }
};

//  QSvgSwitch::QSvgSwitch(QSvgNode *parent)
extern "C" Q_DECL_EXPORT
QSvgSwitch *ritual_ZN10QSvgSwitchC1EP8QSvgNode(QSvgNode *parent) {
  return new CuteQSvgSwitch(parent);
}

//  QSvgSwitch::~QSvgSwitch()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QSvgSwitchD1Ev(QSvgSwitch *self) {
  delete self;
}

//  void QSvgSwitch::drawCommand(QPainter *p, QSvgExtraStates &states)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QSvgSwitch11drawCommandEP8QPainterR15QSvgExtraStates(
    QSvgSwitch *self,
    QPainter *p,
    QSvgExtraStates *states) {
  self->drawCommand(p, *states);
}

//  Type QSvgSwitch::type() const
extern "C" Q_DECL_EXPORT
QSvgNode::Type ritual_ZNK10QSvgSwitch4typeEv(const QSvgSwitch *self) {
  return self->type();
}

//  QSvgNode *QSvgSwitch::childToRender() const
extern "C" Q_DECL_EXPORT
QSvgNode *ritual_ZNK10QSvgSwitch13childToRenderEv(const QSvgSwitch *self) {
  return self->childToRender();
}

//  void QSvgSwitch::init()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QSvgSwitch4initEv(QSvgSwitch *self) {
  self->init();
}

//  a Python function taken by a CuteQSvgSwitch, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSvgSwitch(QSvgSwitch *self, const char *key, void *call) {
  return static_cast<CuteQSvgSwitch *>(self)->take(key, call);
}

//  Type QSvgSwitch::type() const
extern "C" Q_DECL_EXPORT
QSvgNode::Type ritual_own_ZNK10QSvgSwitch4typeEv(const QSvgSwitch *self) {
  return self->QSvgSwitch::type();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>

//  reads the data member QString QSvgSwitch::m_systemLanguage
extern "C" Q_DECL_EXPORT
QString *ritual_get_10QSvgSwitch16m_systemLanguage(QSvgSwitch *self) {
  return new QString(self->m_systemLanguage);
}

//  writes the data member QString QSvgSwitch::m_systemLanguage
extern "C" Q_DECL_EXPORT
void ritual_set_10QSvgSwitch16m_systemLanguage(
    QSvgSwitch *self,
    const QString *value) {
  self->m_systemLanguage = *value;
}

//  reads the data member QString QSvgSwitch::m_systemLanguagePrefix
extern "C" Q_DECL_EXPORT
QString *ritual_get_10QSvgSwitch22m_systemLanguagePrefix(QSvgSwitch *self) {
  return new QString(self->m_systemLanguagePrefix);
}

//  writes the data member QString QSvgSwitch::m_systemLanguagePrefix
extern "C" Q_DECL_EXPORT
void ritual_set_10QSvgSwitch22m_systemLanguagePrefix(
    QSvgSwitch *self,
    const QString *value) {
  self->m_systemLanguagePrefix = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  void QSvgSwitch::drawCommand(QPainter *p, QSvgExtraStates &states)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN10QSvgSwitch11drawCommandEP8QPainterR15QSvgExtraStates(
    QSvgSwitch *self,
    QPainter *p,
    QSvgExtraStates *states) {
  self->QSvgSwitch::drawCommand(p, *states);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSvgSwitch, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSvgSwitch() {
  return new QMetaType(QMetaType::fromType<QSvgSwitch>());
}
