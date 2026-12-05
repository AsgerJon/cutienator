//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/6.12.0/QtDesigner/private/qdesigner_widgetitem_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtDesigner/QtDesigner>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/6.12.0/QtDesigner/private/qdesigner_widgetitem_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qsize.h>

//  const QMetaObject *qdesigner_internal::QDesignerWidgetItem::metaObject()
//      const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK18qdesigner_internal19QDesignerWidgetItem10metaObjectEv(
    const qdesigner_internal::QDesignerWidgetItem *self) {
  return self->metaObject();
}

//  void *qdesigner_internal::QDesignerWidgetItem::qt_metacast(const char
//      *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN18qdesigner_internal19QDesignerWidgetItem11qt_metacastEPKc(
    qdesigner_internal::QDesignerWidgetItem *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  QString qdesigner_internal::QDesignerWidgetItem::tr(const char *s, const
//      char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN18qdesigner_internal19QDesignerWidgetItem2trEPKcS2_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(qdesigner_internal::QDesignerWidgetItem::tr(s, c, n));
}

//  QWidget *qdesigner_internal::QDesignerWidgetItem::constWidget() const
extern "C" Q_DECL_EXPORT
QWidget *ritual_ZNK18qdesigner_internal19QDesignerWidgetItem11constWidgetEv(
    const qdesigner_internal::QDesignerWidgetItem *self) {
  return self->constWidget();
}

//  bool qdesigner_internal::QDesignerWidgetItem::check(const QLayout
//      *layout, QWidget *w, Qt::Orientations *ptrToOrientations)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18qdesigner_internal19QDesignerWidgetItem5checkEPK7QLayoutP7QWidgetP6QFlagsIN2Qt11OrientationEE(
    const QLayout *layout,
    QWidget *w,
    Qt::Orientations *ptrToOrientations) {
  return qdesigner_internal::QDesignerWidgetItem::check(
      layout,
      w,
      ptrToOrientations);
}

//  qdesigner_internal::QDesignerWidgetItem as the QWidgetItemV2 it is built
//      on
extern "C" Q_DECL_EXPORT
QWidgetItemV2 *ritual_cast_qdesigner_internal_QDesignerWidgetItem_QWidgetItemV2(
    qdesigner_internal::QDesignerWidgetItem *self) {
  return static_cast<QWidgetItemV2 *>(self);
}

//  QSize qdesigner_internal::QDesignerWidgetItem::minimumSize() const
extern "C" Q_DECL_EXPORT
QSize *ritual_own_ZNK18qdesigner_internal19QDesignerWidgetItem11minimumSizeEv(
    const qdesigner_internal::QDesignerWidgetItem *self) {
  return new QSize(
      self->qdesigner_internal::QDesignerWidgetItem::minimumSize());
}

//  QSize qdesigner_internal::QDesignerWidgetItem::sizeHint() const
extern "C" Q_DECL_EXPORT
QSize *ritual_own_ZNK18qdesigner_internal19QDesignerWidgetItem8sizeHintEv(
    const qdesigner_internal::QDesignerWidgetItem *self) {
  return new QSize(
      self->qdesigner_internal::QDesignerWidgetItem::sizeHint());
}

//  bool qdesigner_internal::QDesignerWidgetItem::eventFilter(QObject
//      *watched, QEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN18qdesigner_internal19QDesignerWidgetItem11eventFilterEP7QObjectP6QEvent(
    qdesigner_internal::QDesignerWidgetItem *self,
    QObject *watched,
    QEvent *event) {
  return self->qdesigner_internal::QDesignerWidgetItem::eventFilter(
      watched,
      event);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member const Qt::Orientations
//      qdesigner_internal::QDesignerWidgetItem::m_orientations
extern "C" Q_DECL_EXPORT
int ritual_get_18qdesigner_internal19QDesignerWidgetItem14m_orientations(
    qdesigner_internal::QDesignerWidgetItem *self) {
  return static_cast<int>(self->m_orientations.toInt());
}

//  reads the data member QSize
//      qdesigner_internal::QDesignerWidgetItem::m_nonLaidOutMinSize
extern "C" Q_DECL_EXPORT
QSize *ritual_get_18qdesigner_internal19QDesignerWidgetItem19m_nonLaidOutMinSize(
    qdesigner_internal::QDesignerWidgetItem *self) {
  return &self->m_nonLaidOutMinSize;
}

//  writes the data member QSize
//      qdesigner_internal::QDesignerWidgetItem::m_nonLaidOutMinSize
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal19QDesignerWidgetItem19m_nonLaidOutMinSize(
    qdesigner_internal::QDesignerWidgetItem *self,
    const QSize *value) {
  self->m_nonLaidOutMinSize = *value;
}

//  reads the data member QSize
//      qdesigner_internal::QDesignerWidgetItem::m_nonLaidOutSizeHint
extern "C" Q_DECL_EXPORT
QSize *ritual_get_18qdesigner_internal19QDesignerWidgetItem20m_nonLaidOutSizeHint(
    qdesigner_internal::QDesignerWidgetItem *self) {
  return &self->m_nonLaidOutSizeHint;
}

//  writes the data member QSize
//      qdesigner_internal::QDesignerWidgetItem::m_nonLaidOutSizeHint
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal19QDesignerWidgetItem20m_nonLaidOutSizeHint(
    qdesigner_internal::QDesignerWidgetItem *self,
    const QSize *value) {
  self->m_nonLaidOutSizeHint = *value;
}

//  reads the data member const QLayout *
//      qdesigner_internal::QDesignerWidgetItem::m_cachedContainingLayout
extern "C" Q_DECL_EXPORT
const QLayout *ritual_get_18qdesigner_internal19QDesignerWidgetItem24m_cachedContainingLayout(
    qdesigner_internal::QDesignerWidgetItem *self) {
  return self->m_cachedContainingLayout;
}

//  writes the data member const QLayout *
//      qdesigner_internal::QDesignerWidgetItem::m_cachedContainingLayout
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal19QDesignerWidgetItem24m_cachedContainingLayout(
    qdesigner_internal::QDesignerWidgetItem *self,
    const QLayout *value) {
  self->m_cachedContainingLayout = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-30: the rituals
//  the cute class calls that this file, edited by hand before the
//  generator of 2026-11-26, did not have yet.

//  qdesigner_internal::QDesignerWidgetItem::QDesignerWidgetItem(const
//      QLayout *containingLayout, QWidget *w, Qt::Orientations o)
extern "C" Q_DECL_EXPORT
qdesigner_internal::QDesignerWidgetItem *ritual_ZN18qdesigner_internal19QDesignerWidgetItemC1EPK7QLayoutP7QWidget6QFlagsIN2Qt11OrientationEE(
    const QLayout *containingLayout,
    QWidget *w,
    int o) {
  return new qdesigner_internal::QDesignerWidgetItem(
      containingLayout,
      w,
      QFlags<Qt::Orientation>::fromInt(o));
}

//  const QLayout
//      *qdesigner_internal::QDesignerWidgetItem::containingLayout() const
extern "C" Q_DECL_EXPORT
const QLayout *ritual_ZNK18qdesigner_internal19QDesignerWidgetItem16containingLayoutEv(
    const qdesigner_internal::QDesignerWidgetItem *self) {
  return self->containingLayout();
}

//  QSize qdesigner_internal::QDesignerWidgetItem::minimumSize() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK18qdesigner_internal19QDesignerWidgetItem11minimumSizeEv(
    const qdesigner_internal::QDesignerWidgetItem *self) {
  return new QSize(self->minimumSize());
}

//  QSize qdesigner_internal::QDesignerWidgetItem::sizeHint() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK18qdesigner_internal19QDesignerWidgetItem8sizeHintEv(
    const qdesigner_internal::QDesignerWidgetItem *self) {
  return new QSize(self->sizeHint());
}

//  QSize qdesigner_internal::QDesignerWidgetItem::nonLaidOutMinSize() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK18qdesigner_internal19QDesignerWidgetItem17nonLaidOutMinSizeEv(
    const qdesigner_internal::QDesignerWidgetItem *self) {
  return new QSize(self->nonLaidOutMinSize());
}

//  void qdesigner_internal::QDesignerWidgetItem::setNonLaidOutMinSize(const
//      QSize &s)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal19QDesignerWidgetItem20setNonLaidOutMinSizeERK5QSize(
    qdesigner_internal::QDesignerWidgetItem *self,
    const QSize *s) {
  self->setNonLaidOutMinSize(*s);
}

//  QSize qdesigner_internal::QDesignerWidgetItem::nonLaidOutSizeHint() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK18qdesigner_internal19QDesignerWidgetItem18nonLaidOutSizeHintEv(
    const qdesigner_internal::QDesignerWidgetItem *self) {
  return new QSize(self->nonLaidOutSizeHint());
}

//  void qdesigner_internal::QDesignerWidgetItem::setNonLaidOutSizeHint(const
//      QSize &s)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal19QDesignerWidgetItem21setNonLaidOutSizeHintERK5QSize(
    qdesigner_internal::QDesignerWidgetItem *self,
    const QSize *s) {
  self->setNonLaidOutSizeHint(*s);
}

//  void qdesigner_internal::QDesignerWidgetItem::install()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal19QDesignerWidgetItem7installEv() {
  qdesigner_internal::QDesignerWidgetItem::install();
}

//  void qdesigner_internal::QDesignerWidgetItem::deinstall()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal19QDesignerWidgetItem9deinstallEv() {
  qdesigner_internal::QDesignerWidgetItem::deinstall();
}

//  bool qdesigner_internal::QDesignerWidgetItem::isContainer(const
//      QDesignerFormEditorInterface *core, QWidget *w)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18qdesigner_internal19QDesignerWidgetItem11isContainerEPK28QDesignerFormEditorInterfaceP7QWidget(
    const QDesignerFormEditorInterface *core,
    QWidget *w) {
  return qdesigner_internal::QDesignerWidgetItem::isContainer(core, w);
}

//  bool qdesigner_internal::QDesignerWidgetItem::subjectToStretch(const
//      QLayout *layout, QWidget *w)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18qdesigner_internal19QDesignerWidgetItem16subjectToStretchEPK7QLayoutP7QWidget(
    const QLayout *layout,
    QWidget *w) {
  return qdesigner_internal::QDesignerWidgetItem::subjectToStretch(
      layout,
      w);
}

//  bool qdesigner_internal::QDesignerWidgetItem::eventFilter(QObject
//      *watched, QEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18qdesigner_internal19QDesignerWidgetItem11eventFilterEP7QObjectP6QEvent(
    qdesigner_internal::QDesignerWidgetItem *self,
    QObject *watched,
    QEvent *event) {
  return self->eventFilter(watched, event);
}

//  void qdesigner_internal::QDesignerWidgetItem::layoutChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal19QDesignerWidgetItem13layoutChangedEv(
    qdesigner_internal::QDesignerWidgetItem *self) {
  self->layoutChanged();
}

//  void qdesigner_internal::QDesignerWidgetItem::expand(QSize *s) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK18qdesigner_internal19QDesignerWidgetItem6expandEP5QSize(
    const qdesigner_internal::QDesignerWidgetItem *self,
    QSize *s) {
  self->expand(s);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  int
//      qdesigner_internal::QDesignerWidgetItem::qt_metacall(QMetaObject::Cal
//      l a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN18qdesigner_internal19QDesignerWidgetItem11qt_metacallEN11QMetaObject4CallEiPPv(
    qdesigner_internal::QDesignerWidgetItem *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  bool qdesigner_internal::QDesignerWidgetItem::subjectToStretch() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18qdesigner_internal19QDesignerWidgetItem16subjectToStretchEv(
    const qdesigner_internal::QDesignerWidgetItem *self) {
  return self->subjectToStretch();
}
