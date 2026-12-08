//  Written by dev_tooling.RitualGenerator from the records of
//  QtSvg/6.12.0/QtSvg/private/qsvggraphics_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtSvg/private/qtsvgglobal_p.h>
#include <QtSvg/QtSvg>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSvg/private/qsvggraphics_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qpoint.h>
#include <QtCore/qstring.h>
#include <QtCore/qrect.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSvg/private/qsvgstyle_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSvg/private/qsvggraphics_p.h>
#include <QtSvg/private/qsvgstructure_p.h>
#include <QtSvg/private/qsvgfont_p.h>
#include <QtGui/qabstracttextdocumentlayout.h>
#include <QtCore/qdebug.h>
#include <QtCore/qloggingcategory.h>
#include <QtGui/qpainter.h>
#include <QtCore/qscopedvaluerollback.h>
#include <QtGui/qtextcursor.h>
#include <QtGui/qtextdocument.h>
#include <QtGui/private/qfixed_p.h>
#include <QtCore/QElapsedTimer>
#include <QtCore/QLoggingCategory>
#include <math.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtsvg/src/svg/qsvggraphics.cpp, line 601, as _ZN7QSvgUse11drawCommandEP8QPainterR15QSvgExtraStates
inline void QSvgUse::drawCommand(QPainter *p, QSvgExtraStates &states)
{
    if (Q_UNLIKELY(!m_link || isDescendantOf(m_link) || m_recursing))
        return;

    Q_ASSERT(states.nestedUseCount == 0 || states.nestedUseLevel > 0);
    if (states.nestedUseLevel > 3 && states.nestedUseCount > (256 + states.nestedUseLevel * 2)) {
        qCDebug(lcSvgDraw, "Too many nested use nodes at #%s!", qPrintable(m_linkId));
        return;
    }

    QScopedValueRollback<bool> inUseGuard(states.inUse, true);

    if (!m_start.isNull()) {
        p->translate(m_start);
    }
    if (states.nestedUseLevel > 0)
        ++states.nestedUseCount;
    {
        QScopedValueRollback<int> useLevelGuard(states.nestedUseLevel, states.nestedUseLevel + 1);
        QScopedValueRollback<bool> recursingGuard(m_recursing, true);
        m_link->draw(p, states);
    }
    if (states.nestedUseLevel == 0)
        states.nestedUseCount = 0;

    if (!m_start.isNull()) {
        p->translate(-m_start);
    }
}

//  from ../qtsvg/src/svg/qsvggraphics.cpp, line 598, as _ZN7QSvgUseD2Ev
inline QSvgUse::~QSvgUse()
    = default;

//  from ../qtsvg/src/svg/qsvggraphics.cpp, line 699, as _ZNK7QSvgUse14internalBoundsEP8QPainterR15QSvgExtraStates
inline QRectF QSvgUse::internalBounds(QPainter *p, QSvgExtraStates &states) const
{
    QRectF bounds;
    if (Q_LIKELY(m_link && !isDescendantOf(m_link) && !m_recursing)) {
        QScopedValueRollback<bool> guard(m_recursing, true);
        p->translate(m_start);
        bounds = m_link->bounds(p, states);
        p->translate(-m_start);
    }
    return bounds;
}

//  from ../qtsvg/src/svg/qsvggraphics.cpp, line 711, as _ZNK7QSvgUse23decoratedInternalBoundsEP8QPainterR15QSvgExtraStates
inline QRectF QSvgUse::decoratedInternalBounds(QPainter *p, QSvgExtraStates &states) const
{
    QRectF bounds;
    if (Q_LIKELY(m_link && !isDescendantOf(m_link) && !m_recursing)) {
        QScopedValueRollback<bool> guard(m_recursing, true);
        p->translate(m_start);
        bounds = m_link->decoratedBounds(p, states);
        p->translate(-m_start);
    }
    return bounds;
}

//  from ../qtsvg/src/svg/qsvggraphics.cpp, line 686, as _ZNK7QSvgUse4typeEv
inline QSvgNode::Type QSvgUse::type() const
{
    return Use;
}

//  from ../qtsvg/src/svg/qsvggraphics.cpp, line 26, as _Z9lcSvgDrawv
inline const QLoggingCategory &lcSvgDraw()
{
    static const QLoggingCategory category("qt.svg.draw");
    return category;
}

//  from ../qtsvg/src/svg/qsvggraphics.cpp, line 592, as _ZN7QSvgUseC1ERK7QPointFP8QSvgNodeS4_
inline QSvgUse::QSvgUse(const QPointF &start, QSvgNode *parent, QSvgNode *node)
    : QSvgNode(parent), m_link(node), m_start(start), m_recursing(false)
{

}
//  -----------------------------------------------------------------------

//  A QSvgUse that Python can take functions over in. Every QSvgUse
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQSvgUseCall0)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef int (*CuteQSvgUseCall1)(const void *, int *);
typedef const QRectF * (*CuteQSvgUseCall2)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef const QRectF * (*CuteQSvgUseCall3)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef bool (*CuteQSvgUseCall4)(const void *, const QPainter *, const QSvgExtraStates *, int *);
typedef const QRectF * (*CuteQSvgUseCall5)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef const QRectF * (*CuteQSvgUseCall6)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef bool (*CuteQSvgUseCall7)(const void *, int *);
typedef bool (*CuteQSvgUseCall8)(const void *, QPainter *, QSvgExtraStates *, int *);
class CuteQSvgUse : public QSvgUse {
public:
  using QSvgUse::QSvgUse;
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

  //  void QSvgUse::drawCommand(QPainter *p, QSvgExtraStates &states)
  void drawCommand(QPainter *p, QSvgExtraStates &states) override {
    if (taken[0]) {
      int handled = 0;
      CuteQSvgUseCall0 call = reinterpret_cast<CuteQSvgUseCall0>(taken[0]);
      call(this, p, &states, &handled);
      if (handled) return;
    }
    QSvgUse::drawCommand(p, states);
  }

  //  Type QSvgUse::type() const
  QSvgNode::Type type() const override {
    if (taken[1]) {
      int handled = 0;
      CuteQSvgUseCall1 call = reinterpret_cast<CuteQSvgUseCall1>(taken[1]);
      int given = call(this, &handled);
      if (handled) return static_cast<QSvgNode::Type>(given);
    }
    return QSvgUse::type();
  }

  //  QRectF QSvgUse::internalBounds(QPainter *p, QSvgExtraStates &states)
  //      const
  QRectF internalBounds(
      QPainter *p,
      QSvgExtraStates &states) const override {
    if (taken[2]) {
      int handled = 0;
      CuteQSvgUseCall2 call = reinterpret_cast<CuteQSvgUseCall2>(taken[2]);
      const QRectF * given = call(this, p, &states, &handled);
      if (handled && given) return *given;
    }
    return QSvgUse::internalBounds(p, states);
  }

  //  QRectF QSvgUse::decoratedInternalBounds(QPainter *p, QSvgExtraStates
  //      &states) const
  QRectF decoratedInternalBounds(
      QPainter *p,
      QSvgExtraStates &states) const override {
    if (taken[3]) {
      int handled = 0;
      CuteQSvgUseCall3 call = reinterpret_cast<CuteQSvgUseCall3>(taken[3]);
      const QRectF * given = call(this, p, &states, &handled);
      if (handled && given) return *given;
    }
    return QSvgUse::decoratedInternalBounds(p, states);
  }

  //  bool QSvgNode::separateFillStroke(const QPainter *a0, const
  //      QSvgExtraStates &a1) const
  bool separateFillStroke(
      const QPainter *a0,
      const QSvgExtraStates &a1) const override {
    if (taken[4]) {
      int handled = 0;
      CuteQSvgUseCall4 call = reinterpret_cast<CuteQSvgUseCall4>(taken[4]);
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
      CuteQSvgUseCall5 call = reinterpret_cast<CuteQSvgUseCall5>(taken[5]);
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
      CuteQSvgUseCall6 call = reinterpret_cast<CuteQSvgUseCall6>(taken[6]);
      const QRectF * given = call(this, p, &states, &handled);
      if (handled && given) return *given;
    }
    return QSvgNode::decoratedBounds(p, states);
  }

  //  bool QSvgNode::requiresGroupRendering() const
  bool requiresGroupRendering() const override {
    if (taken[7]) {
      int handled = 0;
      CuteQSvgUseCall7 call = reinterpret_cast<CuteQSvgUseCall7>(taken[7]);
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
      CuteQSvgUseCall8 call = reinterpret_cast<CuteQSvgUseCall8>(taken[8]);
      bool given = call(this, p, &states, &handled);
      if (handled) return given;
    }
    return QSvgNode::shouldDrawNode(p, states);
  }
};

//  QSvgUse::QSvgUse(const QPointF &start, QSvgNode *parent, QSvgNode *link)
extern "C" Q_DECL_EXPORT
QSvgUse *ritual_ZN7QSvgUseC1ERK7QPointFP8QSvgNodeS4_(
    const QPointF *start,
    QSvgNode *parent,
    QSvgNode *link) {
  return new CuteQSvgUse(*start, parent, link);
}

//  QSvgUse::QSvgUse(const QPointF &start, QSvgNode *parent, const QString
//      &linkId)
extern "C" Q_DECL_EXPORT
QSvgUse *ritual_ZN7QSvgUseC1ERK7QPointFP8QSvgNodeRK7QString(
    const QPointF *start,
    QSvgNode *parent,
    const QString *linkId) {
  return new CuteQSvgUse(*start, parent, *linkId);
}

//  QSvgUse::~QSvgUse()
extern "C" Q_DECL_EXPORT
void ritual_ZN7QSvgUseD1Ev(QSvgUse *self) {
  delete self;
}

//  void QSvgUse::drawCommand(QPainter *p, QSvgExtraStates &states)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QSvgUse11drawCommandEP8QPainterR15QSvgExtraStates(
    QSvgUse *self,
    QPainter *p,
    QSvgExtraStates *states) {
  self->drawCommand(p, *states);
}

//  Type QSvgUse::type() const
extern "C" Q_DECL_EXPORT
QSvgNode::Type ritual_ZNK7QSvgUse4typeEv(const QSvgUse *self) {
  return self->type();
}

//  QRectF QSvgUse::internalBounds(QPainter *p, QSvgExtraStates &states)
//      const
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZNK7QSvgUse14internalBoundsEP8QPainterR15QSvgExtraStates(
    const QSvgUse *self,
    QPainter *p,
    QSvgExtraStates *states) {
  return new QRectF(self->internalBounds(p, *states));
}

//  QRectF QSvgUse::decoratedInternalBounds(QPainter *p, QSvgExtraStates
//      &states) const
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZNK7QSvgUse23decoratedInternalBoundsEP8QPainterR15QSvgExtraStates(
    const QSvgUse *self,
    QPainter *p,
    QSvgExtraStates *states) {
  return new QRectF(self->decoratedInternalBounds(p, *states));
}

//  bool QSvgUse::isResolved() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK7QSvgUse10isResolvedEv(const QSvgUse *self) {
  return self->isResolved();
}

//  const QString &QSvgUse::linkId() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK7QSvgUse6linkIdEv(const QSvgUse *self) {
  return new QString(self->linkId());
}

//  void QSvgUse::setLink(QSvgNode *link)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QSvgUse7setLinkEP8QSvgNode(QSvgUse *self, QSvgNode *link) {
  self->setLink(link);
}

//  QSvgNode *QSvgUse::link() const
extern "C" Q_DECL_EXPORT
QSvgNode *ritual_ZNK7QSvgUse4linkEv(const QSvgUse *self) {
  return self->link();
}

//  QPointF QSvgUse::start() const
extern "C" Q_DECL_EXPORT
QPointF *ritual_ZNK7QSvgUse5startEv(const QSvgUse *self) {
  return new QPointF(self->start());
}

//  bool QSvgUse::isRecursing() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK7QSvgUse11isRecursingEv(const QSvgUse *self) {
  return self->isRecursing();
}

//  a Python function taken by a CuteQSvgUse, for the function named by the
//      key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSvgUse(QSvgUse *self, const char *key, void *call) {
  return static_cast<CuteQSvgUse *>(self)->take(key, call);
}

//  Type QSvgUse::type() const
extern "C" Q_DECL_EXPORT
QSvgNode::Type ritual_own_ZNK7QSvgUse4typeEv(const QSvgUse *self) {
  return self->QSvgUse::type();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QSvgNode * QSvgUse::m_link
extern "C" Q_DECL_EXPORT
QSvgNode *ritual_get_7QSvgUse6m_link(QSvgUse *self) {
  return self->m_link;
}

//  writes the data member QSvgNode * QSvgUse::m_link
extern "C" Q_DECL_EXPORT
void ritual_set_7QSvgUse6m_link(QSvgUse *self, QSvgNode *value) {
  self->m_link = value;
}

//  reads the data member QPointF QSvgUse::m_start
extern "C" Q_DECL_EXPORT
QPointF *ritual_get_7QSvgUse7m_start(QSvgUse *self) {
  return &self->m_start;
}

//  writes the data member QPointF QSvgUse::m_start
extern "C" Q_DECL_EXPORT
void ritual_set_7QSvgUse7m_start(QSvgUse *self, const QPointF *value) {
  self->m_start = *value;
}

//  reads the data member QString QSvgUse::m_linkId
extern "C" Q_DECL_EXPORT
QString *ritual_get_7QSvgUse8m_linkId(QSvgUse *self) {
  return new QString(self->m_linkId);
}

//  writes the data member QString QSvgUse::m_linkId
extern "C" Q_DECL_EXPORT
void ritual_set_7QSvgUse8m_linkId(QSvgUse *self, const QString *value) {
  self->m_linkId = *value;
}

//  reads the data member bool QSvgUse::m_recursing
extern "C" Q_DECL_EXPORT
bool ritual_get_7QSvgUse11m_recursing(QSvgUse *self) {
  return self->m_recursing;
}

//  writes the data member bool QSvgUse::m_recursing
extern "C" Q_DECL_EXPORT
void ritual_set_7QSvgUse11m_recursing(QSvgUse *self, bool value) {
  self->m_recursing = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  void QSvgUse::drawCommand(QPainter *p, QSvgExtraStates &states)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN7QSvgUse11drawCommandEP8QPainterR15QSvgExtraStates(
    QSvgUse *self,
    QPainter *p,
    QSvgExtraStates *states) {
  self->QSvgUse::drawCommand(p, *states);
}

//  QRectF QSvgUse::internalBounds(QPainter *p, QSvgExtraStates &states)
//      const
extern "C" Q_DECL_EXPORT
QRectF *ritual_own_ZNK7QSvgUse14internalBoundsEP8QPainterR15QSvgExtraStates(
    const QSvgUse *self,
    QPainter *p,
    QSvgExtraStates *states) {
  return new QRectF(self->QSvgUse::internalBounds(p, *states));
}

//  QRectF QSvgUse::decoratedInternalBounds(QPainter *p, QSvgExtraStates
//      &states) const
extern "C" Q_DECL_EXPORT
QRectF *ritual_own_ZNK7QSvgUse23decoratedInternalBoundsEP8QPainterR15QSvgExtraStates(
    const QSvgUse *self,
    QPainter *p,
    QSvgExtraStates *states) {
  return new QRectF(self->QSvgUse::decoratedInternalBounds(p, *states));
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSvgUse, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSvgUse() {
  return new QMetaType(QMetaType::fromType<QSvgUse>());
}
