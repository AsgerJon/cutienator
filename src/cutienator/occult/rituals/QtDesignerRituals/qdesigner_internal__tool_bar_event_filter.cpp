//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/6.12.0/QtDesigner/private/qdesigner_toolbar_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtDesigner/QtDesigner>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/6.12.0/QtDesigner/private/qdesigner_toolbar_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  const QMetaObject *qdesigner_internal::ToolBarEventFilter::metaObject()
//      const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK18qdesigner_internal18ToolBarEventFilter10metaObjectEv(
    const qdesigner_internal::ToolBarEventFilter *self) {
  return self->metaObject();
}

//  void *qdesigner_internal::ToolBarEventFilter::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN18qdesigner_internal18ToolBarEventFilter11qt_metacastEPKc(
    qdesigner_internal::ToolBarEventFilter *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  QString qdesigner_internal::ToolBarEventFilter::tr(const char *s, const
//      char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN18qdesigner_internal18ToolBarEventFilter2trEPKcS2_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(qdesigner_internal::ToolBarEventFilter::tr(s, c, n));
}

//  QAction *qdesigner_internal::ToolBarEventFilter::createAction(QDesignerFo
//      rmWindowInterface *fw, const QString &objectName, bool separator)
extern "C" Q_DECL_EXPORT
QAction *ritual_ZN18qdesigner_internal18ToolBarEventFilter12createActionEP28QDesignerFormWindowInterfaceRK7QStringb(
    QDesignerFormWindowInterface *fw,
    const QString *objectName,
    bool separator) {
  return qdesigner_internal::ToolBarEventFilter::createAction(
      fw,
      *objectName,
      separator);
}

//  bool qdesigner_internal::ToolBarEventFilter::eventFilter(QObject
//      *watched, QEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN18qdesigner_internal18ToolBarEventFilter11eventFilterEP7QObjectP6QEvent(
    qdesigner_internal::ToolBarEventFilter *self,
    QObject *watched,
    QEvent *event) {
  return self->qdesigner_internal::ToolBarEventFilter::eventFilter(
      watched,
      event);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qpoint.h>

//  reads the data member QToolBar *
//      qdesigner_internal::ToolBarEventFilter::m_toolBar
extern "C" Q_DECL_EXPORT
QToolBar *ritual_get_18qdesigner_internal18ToolBarEventFilter9m_toolBar(
    qdesigner_internal::ToolBarEventFilter *self) {
  return self->m_toolBar;
}

//  writes the data member QToolBar *
//      qdesigner_internal::ToolBarEventFilter::m_toolBar
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal18ToolBarEventFilter9m_toolBar(
    qdesigner_internal::ToolBarEventFilter *self,
    QToolBar *value) {
  self->m_toolBar = value;
}

//  reads the data member PromotionTaskMenu *
//      qdesigner_internal::ToolBarEventFilter::m_promotionTaskMenu
extern "C" Q_DECL_EXPORT
qdesigner_internal::PromotionTaskMenu *ritual_get_18qdesigner_internal18ToolBarEventFilter19m_promotionTaskMenu(
    qdesigner_internal::ToolBarEventFilter *self) {
  return self->m_promotionTaskMenu;
}

//  writes the data member PromotionTaskMenu *
//      qdesigner_internal::ToolBarEventFilter::m_promotionTaskMenu
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal18ToolBarEventFilter19m_promotionTaskMenu(
    qdesigner_internal::ToolBarEventFilter *self,
    qdesigner_internal::PromotionTaskMenu *value) {
  self->m_promotionTaskMenu = value;
}

//  reads the data member QPoint
//      qdesigner_internal::ToolBarEventFilter::m_startPosition
extern "C" Q_DECL_EXPORT
QPoint *ritual_get_18qdesigner_internal18ToolBarEventFilter15m_startPosition(
    qdesigner_internal::ToolBarEventFilter *self) {
  return &self->m_startPosition;
}

//  writes the data member QPoint
//      qdesigner_internal::ToolBarEventFilter::m_startPosition
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal18ToolBarEventFilter15m_startPosition(
    qdesigner_internal::ToolBarEventFilter *self,
    const QPoint *value) {
  self->m_startPosition = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-30: the rituals
//  the cute class calls that this file, edited by hand before the
//  generator of 2026-11-26, did not have yet.

#include <QtCore/qrect.h>
#include <QtGui/qaction.h>
#include <QtCore/qlist.h>

//  void qdesigner_internal::ToolBarEventFilter::install(QToolBar *tb)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal18ToolBarEventFilter7installEP8QToolBar(
    QToolBar *tb) {
  qdesigner_internal::ToolBarEventFilter::install(tb);
}

//  QAction *qdesigner_internal::ToolBarEventFilter::actionAt(const QToolBar
//      *tb, const QPoint &pos)
extern "C" Q_DECL_EXPORT
QAction *ritual_ZN18qdesigner_internal18ToolBarEventFilter8actionAtEPK8QToolBarRK6QPoint(
    const QToolBar *tb,
    const QPoint *pos) {
  return qdesigner_internal::ToolBarEventFilter::actionAt(tb, *pos);
}

//  bool qdesigner_internal::ToolBarEventFilter::withinHandleArea(const
//      QToolBar *tb, const QPoint &pos)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18qdesigner_internal18ToolBarEventFilter16withinHandleAreaEPK8QToolBarRK6QPoint(
    const QToolBar *tb,
    const QPoint *pos) {
  return qdesigner_internal::ToolBarEventFilter::withinHandleArea(tb, *pos);
}

//  QRect qdesigner_internal::ToolBarEventFilter::handleArea(const QToolBar
//      *tb)
extern "C" Q_DECL_EXPORT
QRect *ritual_ZN18qdesigner_internal18ToolBarEventFilter10handleAreaEPK8QToolBar(
    const QToolBar *tb) {
  return new QRect(qdesigner_internal::ToolBarEventFilter::handleArea(tb));
}

//  QRect qdesigner_internal::ToolBarEventFilter::freeArea(const QToolBar
//      *tb)
extern "C" Q_DECL_EXPORT
QRect *ritual_ZN18qdesigner_internal18ToolBarEventFilter8freeAreaEPK8QToolBar(
    const QToolBar *tb) {
  return new QRect(qdesigner_internal::ToolBarEventFilter::freeArea(tb));
}

//  bool qdesigner_internal::ToolBarEventFilter::eventFilter(QObject
//      *watched, QEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18qdesigner_internal18ToolBarEventFilter11eventFilterEP7QObjectP6QEvent(
    qdesigner_internal::ToolBarEventFilter *self,
    QObject *watched,
    QEvent *event) {
  return self->eventFilter(watched, event);
}

//  QList<QAction *>
//      qdesigner_internal::ToolBarEventFilter::contextMenuActions(const
//      QPoint &globalPos)
extern "C" Q_DECL_EXPORT
QList<QAction *> *ritual_ZN18qdesigner_internal18ToolBarEventFilter18contextMenuActionsERK6QPoint(
    qdesigner_internal::ToolBarEventFilter *self,
    const QPoint *globalPos) {
  return new QList<QAction *>(self->contextMenuActions(*globalPos));
}

//  ToolBarEventFilter
//      *qdesigner_internal::ToolBarEventFilter::eventFilterOf(const QToolBar
//      *tb)
extern "C" Q_DECL_EXPORT
qdesigner_internal::ToolBarEventFilter *ritual_ZN18qdesigner_internal18ToolBarEventFilter13eventFilterOfEPK8QToolBar(
    const QToolBar *tb) {
  return qdesigner_internal::ToolBarEventFilter::eventFilterOf(tb);
}

//  void qdesigner_internal::ToolBarEventFilter::slotRemoveSelectedAction()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal18ToolBarEventFilter24slotRemoveSelectedActionEv(
    qdesigner_internal::ToolBarEventFilter *self) {
  self->slotRemoveSelectedAction();
}

//  void qdesigner_internal::ToolBarEventFilter::slotRemoveToolBar()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal18ToolBarEventFilter17slotRemoveToolBarEv(
    qdesigner_internal::ToolBarEventFilter *self) {
  self->slotRemoveToolBar();
}

//  void qdesigner_internal::ToolBarEventFilter::slotInsertSeparator()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal18ToolBarEventFilter19slotInsertSeparatorEv(
    qdesigner_internal::ToolBarEventFilter *self) {
  self->slotInsertSeparator();
}

//  qdesigner_internal::ToolBarEventFilter::ToolBarEventFilter(QToolBar *tb)
extern "C" Q_DECL_EXPORT
qdesigner_internal::ToolBarEventFilter *ritual_ZN18qdesigner_internal18ToolBarEventFilterC1EP8QToolBar(
    QToolBar *tb) {
  return new qdesigner_internal::ToolBarEventFilter(tb);
}

//  bool qdesigner_internal::ToolBarEventFilter::handleContextMenuEvent(QCont
//      extMenuEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18qdesigner_internal18ToolBarEventFilter22handleContextMenuEventEP17QContextMenuEvent(
    qdesigner_internal::ToolBarEventFilter *self,
    QContextMenuEvent *event) {
  return self->handleContextMenuEvent(event);
}

//  bool qdesigner_internal::ToolBarEventFilter::handleDragEnterMoveEvent(QDr
//      agMoveEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18qdesigner_internal18ToolBarEventFilter24handleDragEnterMoveEventEP14QDragMoveEvent(
    qdesigner_internal::ToolBarEventFilter *self,
    QDragMoveEvent *event) {
  return self->handleDragEnterMoveEvent(event);
}

//  bool qdesigner_internal::ToolBarEventFilter::handleDragLeaveEvent(QDragLe
//      aveEvent *a0)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18qdesigner_internal18ToolBarEventFilter20handleDragLeaveEventEP15QDragLeaveEvent(
    qdesigner_internal::ToolBarEventFilter *self,
    QDragLeaveEvent *a0) {
  return self->handleDragLeaveEvent(a0);
}

//  bool qdesigner_internal::ToolBarEventFilter::handleDropEvent(QDropEvent
//      *event)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18qdesigner_internal18ToolBarEventFilter15handleDropEventEP10QDropEvent(
    qdesigner_internal::ToolBarEventFilter *self,
    QDropEvent *event) {
  return self->handleDropEvent(event);
}

//  bool
//      qdesigner_internal::ToolBarEventFilter::handleMousePressEvent(QMouseE
//      vent *event)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18qdesigner_internal18ToolBarEventFilter21handleMousePressEventEP11QMouseEvent(
    qdesigner_internal::ToolBarEventFilter *self,
    QMouseEvent *event) {
  return self->handleMousePressEvent(event);
}

//  bool qdesigner_internal::ToolBarEventFilter::handleMouseReleaseEvent(QMou
//      seEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18qdesigner_internal18ToolBarEventFilter23handleMouseReleaseEventEP11QMouseEvent(
    qdesigner_internal::ToolBarEventFilter *self,
    QMouseEvent *event) {
  return self->handleMouseReleaseEvent(event);
}

//  bool
//      qdesigner_internal::ToolBarEventFilter::handleMouseMoveEvent(QMouseEv
//      ent *event)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18qdesigner_internal18ToolBarEventFilter20handleMouseMoveEventEP11QMouseEvent(
    qdesigner_internal::ToolBarEventFilter *self,
    QMouseEvent *event) {
  return self->handleMouseMoveEvent(event);
}

//  QDesignerFormWindowInterface
//      *qdesigner_internal::ToolBarEventFilter::formWindow() const
extern "C" Q_DECL_EXPORT
QDesignerFormWindowInterface *ritual_ZNK18qdesigner_internal18ToolBarEventFilter10formWindowEv(
    const qdesigner_internal::ToolBarEventFilter *self) {
  return self->formWindow();
}

//  void qdesigner_internal::ToolBarEventFilter::adjustDragIndicator(const
//      QPoint &pos)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal18ToolBarEventFilter19adjustDragIndicatorERK6QPoint(
    qdesigner_internal::ToolBarEventFilter *self,
    const QPoint *pos) {
  self->adjustDragIndicator(*pos);
}

//  void qdesigner_internal::ToolBarEventFilter::hideDragIndicator()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal18ToolBarEventFilter17hideDragIndicatorEv(
    qdesigner_internal::ToolBarEventFilter *self) {
  self->hideDragIndicator();
}

//  bool qdesigner_internal::ToolBarEventFilter::startDrag(const QPoint &pos,
//      Qt::KeyboardModifiers modifiers)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18qdesigner_internal18ToolBarEventFilter9startDragERK6QPoint6QFlagsIN2Qt16KeyboardModifierEE(
    qdesigner_internal::ToolBarEventFilter *self,
    const QPoint *pos,
    int modifiers) {
  return self->startDrag(
      *pos,
      QFlags<Qt::KeyboardModifier>::fromInt(modifiers));
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  int qdesigner_internal::ToolBarEventFilter::qt_metacall(QMetaObject::Call
//      a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN18qdesigner_internal18ToolBarEventFilter11qt_metacallEN11QMetaObject4CallEiPPv(
    qdesigner_internal::ToolBarEventFilter *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  bool qdesigner_internal::ToolBarEventFilter::withinHandleArea(const
//      QPoint &pos) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18qdesigner_internal18ToolBarEventFilter16withinHandleAreaERK6QPoint(
    const qdesigner_internal::ToolBarEventFilter *self,
    const QPoint *pos) {
  return self->withinHandleArea(*pos);
}
