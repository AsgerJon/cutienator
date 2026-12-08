//  Written by dev_tooling.RitualGenerator from the records of
//  QtSvg/6.12.0/QtSvg/private/qsvggraphics_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtSvg/private/qtsvgglobal_p.h>
#include <QtSvg/QtSvg>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSvg/private/qsvggraphics_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qpoint.h>
#include <QtCore/qsize.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSvg/private/qsvgstyle_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstringview.h>
#include <QtCore/qstring.h>
#include <QtCore/qrect.h>
#include <QtCore/qlist.h>
#include <cstring>

//  A QSvgText that Python can take functions over in. Every QSvgText
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQSvgTextCall0)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef bool (*CuteQSvgTextCall1)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef int (*CuteQSvgTextCall2)(const void *, int *);
typedef bool (*CuteQSvgTextCall3)(const void *, const QPainter *, const QSvgExtraStates *, int *);
typedef const QRectF * (*CuteQSvgTextCall4)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef const QRectF * (*CuteQSvgTextCall5)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef const QRectF * (*CuteQSvgTextCall6)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef const QRectF * (*CuteQSvgTextCall7)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef bool (*CuteQSvgTextCall8)(const void *, int *);
class CuteQSvgText : public QSvgText {
public:
  using QSvgText::QSvgText;
  void *taken[9] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN8QSvgNode11drawCommandEP8QPainterR15QSvgExtraStates")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode14shouldDrawNodeEP8QPainterR15QSvgExtraStates")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode4typeEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode18separateFillStrokeEPK8QPainterRK15QSvgExtraStates")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode18internalFastBoundsEP8QPainterR15QSvgExtraStates")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode14internalBoundsEP8QPainterR15QSvgExtraStates")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode23decoratedInternalBoundsEP8QPainterR15QSvgExtraStates")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode15decoratedBoundsEP8QPainterR15QSvgExtraStates")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode22requiresGroupRenderingEv")) {
      taken[8] = call;
      return true;
    }
    return false;
  }

  //  void QSvgText::drawCommand(QPainter *p, QSvgExtraStates &states)
  void drawCommand(QPainter *p, QSvgExtraStates &states) override {
    if (taken[0]) {
      int handled = 0;
      CuteQSvgTextCall0 call = reinterpret_cast<CuteQSvgTextCall0>(taken[0]);
      call(this, p, &states, &handled);
      if (handled) return;
    }
    QSvgText::drawCommand(p, states);
  }

  //  bool QSvgText::shouldDrawNode(QPainter *p, QSvgExtraStates &states)
  //      const
  bool shouldDrawNode(QPainter *p, QSvgExtraStates &states) const override {
    if (taken[1]) {
      int handled = 0;
      CuteQSvgTextCall1 call = reinterpret_cast<CuteQSvgTextCall1>(taken[1]);
      bool given = call(this, p, &states, &handled);
      if (handled) return given;
    }
    return QSvgText::shouldDrawNode(p, states);
  }

  //  Type QSvgText::type() const
  QSvgNode::Type type() const override {
    if (taken[2]) {
      int handled = 0;
      CuteQSvgTextCall2 call = reinterpret_cast<CuteQSvgTextCall2>(taken[2]);
      int given = call(this, &handled);
      if (handled) return static_cast<QSvgNode::Type>(given);
    }
    return QSvgText::type();
  }

  //  bool QSvgText::separateFillStroke(const QPainter *a0, const
  //      QSvgExtraStates &a1) const
  bool separateFillStroke(
      const QPainter *a0,
      const QSvgExtraStates &a1) const override {
    if (taken[3]) {
      int handled = 0;
      CuteQSvgTextCall3 call = reinterpret_cast<CuteQSvgTextCall3>(taken[3]);
      bool given = call(this, a0, &a1, &handled);
      if (handled) return given;
    }
    return QSvgText::separateFillStroke(a0, a1);
  }

  //  QRectF QSvgText::internalFastBounds(QPainter *p, QSvgExtraStates
  //      &states) const
  QRectF internalFastBounds(
      QPainter *p,
      QSvgExtraStates &states) const override {
    if (taken[4]) {
      int handled = 0;
      CuteQSvgTextCall4 call = reinterpret_cast<CuteQSvgTextCall4>(taken[4]);
      const QRectF * given = call(this, p, &states, &handled);
      if (handled && given) return *given;
    }
    return QSvgText::internalFastBounds(p, states);
  }

  //  QRectF QSvgText::internalBounds(QPainter *p, QSvgExtraStates &states)
  //      const
  QRectF internalBounds(
      QPainter *p,
      QSvgExtraStates &states) const override {
    if (taken[5]) {
      int handled = 0;
      CuteQSvgTextCall5 call = reinterpret_cast<CuteQSvgTextCall5>(taken[5]);
      const QRectF * given = call(this, p, &states, &handled);
      if (handled && given) return *given;
    }
    return QSvgText::internalBounds(p, states);
  }

  //  QRectF QSvgNode::decoratedInternalBounds(QPainter *p, QSvgExtraStates
  //      &states) const
  QRectF decoratedInternalBounds(
      QPainter *p,
      QSvgExtraStates &states) const override {
    if (taken[6]) {
      int handled = 0;
      CuteQSvgTextCall6 call = reinterpret_cast<CuteQSvgTextCall6>(taken[6]);
      const QRectF * given = call(this, p, &states, &handled);
      if (handled && given) return *given;
    }
    return QSvgNode::decoratedInternalBounds(p, states);
  }

  //  QRectF QSvgNode::decoratedBounds(QPainter *p, QSvgExtraStates
  //      &states) const
  QRectF decoratedBounds(
      QPainter *p,
      QSvgExtraStates &states) const override {
    if (taken[7]) {
      int handled = 0;
      CuteQSvgTextCall7 call = reinterpret_cast<CuteQSvgTextCall7>(taken[7]);
      const QRectF * given = call(this, p, &states, &handled);
      if (handled && given) return *given;
    }
    return QSvgNode::decoratedBounds(p, states);
  }

  //  bool QSvgNode::requiresGroupRendering() const
  bool requiresGroupRendering() const override {
    if (taken[8]) {
      int handled = 0;
      CuteQSvgTextCall8 call = reinterpret_cast<CuteQSvgTextCall8>(taken[8]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return QSvgNode::requiresGroupRendering();
  }
};

//  QSvgText::QSvgText(QSvgNode *parent, const QPointF &coord)
extern "C" Q_DECL_EXPORT
QSvgText *ritual_ZN8QSvgTextC1EP8QSvgNodeRK7QPointF(
    QSvgNode *parent,
    const QPointF *coord) {
  return new CuteQSvgText(parent, *coord);
}

//  QSvgText::~QSvgText()
extern "C" Q_DECL_EXPORT
void ritual_ZN8QSvgTextD1Ev(QSvgText *self) {
  delete self;
}

//  void QSvgText::setTextArea(const QSizeF &size)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QSvgText11setTextAreaERK6QSizeF(
    QSvgText *self,
    const QSizeF *size) {
  self->setTextArea(*size);
}

//  void QSvgText::drawCommand(QPainter *p, QSvgExtraStates &states)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QSvgText11drawCommandEP8QPainterR15QSvgExtraStates(
    QSvgText *self,
    QPainter *p,
    QSvgExtraStates *states) {
  self->drawCommand(p, *states);
}

//  bool QSvgText::shouldDrawNode(QPainter *p, QSvgExtraStates &states) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK8QSvgText14shouldDrawNodeEP8QPainterR15QSvgExtraStates(
    const QSvgText *self,
    QPainter *p,
    QSvgExtraStates *states) {
  return self->shouldDrawNode(p, *states);
}

//  Type QSvgText::type() const
extern "C" Q_DECL_EXPORT
QSvgNode::Type ritual_ZNK8QSvgText4typeEv(const QSvgText *self) {
  return self->type();
}

//  bool QSvgText::separateFillStroke(const QPainter *a0, const
//      QSvgExtraStates &a1) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK8QSvgText18separateFillStrokeEPK8QPainterRK15QSvgExtraStates(
    const QSvgText *self,
    const QPainter *a0,
    const QSvgExtraStates *a1) {
  return self->separateFillStroke(a0, *a1);
}

//  void QSvgText::addTspan(QSvgTspan *tspan)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QSvgText8addTspanEP9QSvgTspan(
    QSvgText *self,
    QSvgTspan *tspan) {
  self->addTspan(tspan);
}

//  const QList<QSvgTspan *> QSvgText::tspans() const
extern "C" Q_DECL_EXPORT
QList<QSvgTspan *> *ritual_ZNK8QSvgText6tspansEv(const QSvgText *self) {
  return new QList<QSvgTspan *>(self->tspans());
}

//  void QSvgText::addText(QStringView text)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QSvgText7addTextE11QStringView(
    QSvgText *self,
    const QString *text) {
  self->addText(QStringView(*text));
}

//  void QSvgText::addLineBreak()
extern "C" Q_DECL_EXPORT
void ritual_ZN8QSvgText12addLineBreakEv(QSvgText *self) {
  self->addLineBreak();
}

//  void QSvgText::setWhitespaceMode(WhitespaceMode mode)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QSvgText17setWhitespaceModeENS_14WhitespaceModeE(
    QSvgText *self,
    QSvgText::WhitespaceMode mode) {
  self->setWhitespaceMode(mode);
}

//  QRectF QSvgText::internalFastBounds(QPainter *p, QSvgExtraStates &states)
//      const
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZNK8QSvgText18internalFastBoundsEP8QPainterR15QSvgExtraStates(
    const QSvgText *self,
    QPainter *p,
    QSvgExtraStates *states) {
  return new QRectF(self->internalFastBounds(p, *states));
}

//  QRectF QSvgText::internalBounds(QPainter *p, QSvgExtraStates &states)
//      const
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZNK8QSvgText14internalBoundsEP8QPainterR15QSvgExtraStates(
    const QSvgText *self,
    QPainter *p,
    QSvgExtraStates *states) {
  return new QRectF(self->internalBounds(p, *states));
}

//  QPointF QSvgText::position() const
extern "C" Q_DECL_EXPORT
QPointF *ritual_ZNK8QSvgText8positionEv(const QSvgText *self) {
  return new QPointF(self->position());
}

//  QSizeF QSvgText::size() const
extern "C" Q_DECL_EXPORT
QSizeF *ritual_ZNK8QSvgText4sizeEv(const QSvgText *self) {
  return new QSizeF(self->size());
}

//  WhitespaceMode QSvgText::whitespaceMode() const
extern "C" Q_DECL_EXPORT
QSvgText::WhitespaceMode ritual_ZNK8QSvgText14whitespaceModeEv(
    const QSvgText *self) {
  return self->whitespaceMode();
}

//  void QSvgText::draw_helper(QPainter *p, QSvgExtraStates &states, QRectF
//      *boundingRect) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK8QSvgText11draw_helperEP8QPainterR15QSvgExtraStatesP6QRectF(
    const QSvgText *self,
    QPainter *p,
    QSvgExtraStates *states,
    QRectF *boundingRect) {
  self->draw_helper(p, *states, boundingRect);
}

//  a Python function taken by a CuteQSvgText, for the function named by the
//      key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSvgText(QSvgText *self, const char *key, void *call) {
  return static_cast<CuteQSvgText *>(self)->take(key, call);
}

//  Type QSvgText::type() const
extern "C" Q_DECL_EXPORT
QSvgNode::Type ritual_own_ZNK8QSvgText4typeEv(const QSvgText *self) {
  return self->QSvgText::type();
}

//  bool QSvgText::separateFillStroke(const QPainter *a0, const
//      QSvgExtraStates &a1) const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK8QSvgText18separateFillStrokeEPK8QPainterRK15QSvgExtraStates(
    const QSvgText *self,
    const QPainter *a0,
    const QSvgExtraStates *a1) {
  return self->QSvgText::separateFillStroke(a0, *a1);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QPointF QSvgText::m_coord
extern "C" Q_DECL_EXPORT
QPointF *ritual_get_8QSvgText7m_coord(QSvgText *self) {
  return &self->m_coord;
}

//  writes the data member QPointF QSvgText::m_coord
extern "C" Q_DECL_EXPORT
void ritual_set_8QSvgText7m_coord(QSvgText *self, const QPointF *value) {
  self->m_coord = *value;
}

//  reads the data member QSizeF QSvgText::m_size
extern "C" Q_DECL_EXPORT
QSizeF *ritual_get_8QSvgText6m_size(QSvgText *self) {
  return &self->m_size;
}

//  writes the data member QSizeF QSvgText::m_size
extern "C" Q_DECL_EXPORT
void ritual_set_8QSvgText6m_size(QSvgText *self, const QSizeF *value) {
  self->m_size = *value;
}

//  reads the data member QList<QSvgTspan *> QSvgText::m_tspans
extern "C" Q_DECL_EXPORT
QList<QSvgTspan *> *ritual_get_8QSvgText8m_tspans(QSvgText *self) {
  return &self->m_tspans;
}

//  writes the data member QList<QSvgTspan *> QSvgText::m_tspans
extern "C" Q_DECL_EXPORT
void ritual_set_8QSvgText8m_tspans(
    QSvgText *self,
    const QList<QSvgTspan *> *value) {
  self->m_tspans = *value;
}

//  reads the data member Type QSvgText::m_type
extern "C" Q_DECL_EXPORT
QSvgNode::Type ritual_get_8QSvgText6m_type(QSvgText *self) {
  return self->m_type;
}

//  writes the data member Type QSvgText::m_type
extern "C" Q_DECL_EXPORT
void ritual_set_8QSvgText6m_type(QSvgText *self, QSvgNode::Type value) {
  self->m_type = value;
}

//  reads the data member WhitespaceMode QSvgText::m_mode
extern "C" Q_DECL_EXPORT
QSvgText::WhitespaceMode ritual_get_8QSvgText6m_mode(QSvgText *self) {
  return self->m_mode;
}

//  writes the data member WhitespaceMode QSvgText::m_mode
extern "C" Q_DECL_EXPORT
void ritual_set_8QSvgText6m_mode(
    QSvgText *self,
    QSvgText::WhitespaceMode value) {
  self->m_mode = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  void QSvgText::drawCommand(QPainter *p, QSvgExtraStates &states)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN8QSvgText11drawCommandEP8QPainterR15QSvgExtraStates(
    QSvgText *self,
    QPainter *p,
    QSvgExtraStates *states) {
  self->QSvgText::drawCommand(p, *states);
}

//  bool QSvgText::shouldDrawNode(QPainter *p, QSvgExtraStates &states) const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK8QSvgText14shouldDrawNodeEP8QPainterR15QSvgExtraStates(
    const QSvgText *self,
    QPainter *p,
    QSvgExtraStates *states) {
  return self->QSvgText::shouldDrawNode(p, *states);
}

//  QRectF QSvgText::internalFastBounds(QPainter *p, QSvgExtraStates &states)
//      const
extern "C" Q_DECL_EXPORT
QRectF *ritual_own_ZNK8QSvgText18internalFastBoundsEP8QPainterR15QSvgExtraStates(
    const QSvgText *self,
    QPainter *p,
    QSvgExtraStates *states) {
  return new QRectF(self->QSvgText::internalFastBounds(p, *states));
}

//  QRectF QSvgText::internalBounds(QPainter *p, QSvgExtraStates &states)
//      const
extern "C" Q_DECL_EXPORT
QRectF *ritual_own_ZNK8QSvgText14internalBoundsEP8QPainterR15QSvgExtraStates(
    const QSvgText *self,
    QPainter *p,
    QSvgExtraStates *states) {
  return new QRectF(self->QSvgText::internalBounds(p, *states));
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSvgText, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSvgText() {
  return new QMetaType(QMetaType::fromType<QSvgText>());
}
