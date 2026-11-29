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
