//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/6.12.0/QtDesigner/private/spacer_widget_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtDesigner/QtDesigner>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/6.12.0/QtDesigner/private/spacer_widget_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qsize.h>

//  Only a class built on Spacer may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnSpacer : Spacer {
  using Spacer::paintEvent;
  using Spacer::resizeEvent;
};

//  const QMetaObject *Spacer::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK6Spacer10metaObjectEv(const Spacer *self) {
  return self->metaObject();
}

//  void *Spacer::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN6Spacer11qt_metacastEPKc(Spacer *self, const char *a0) {
  return self->qt_metacast(a0);
}

//  int Spacer::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN6Spacer11qt_metacallEN11QMetaObject4CallEiPPv(
    Spacer *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString Spacer::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN6Spacer2trEPKcS1_i(const char *s, const char *c, int n) {
  return new QString(Spacer::tr(s, c, n));
}

//  Spacer::Spacer(QWidget *parent)
extern "C" Q_DECL_EXPORT
Spacer *ritual_ZN6SpacerC1EP7QWidget(QWidget *parent) {
  return new Spacer(parent);
}

//  QSize Spacer::sizeHint() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK6Spacer8sizeHintEv(const Spacer *self) {
  return new QSize(self->sizeHint());
}

//  QSize Spacer::sizeHintProperty() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK6Spacer16sizeHintPropertyEv(const Spacer *self) {
  return new QSize(self->sizeHintProperty());
}

//  void Spacer::setSizeHintProperty(const QSize &s)
extern "C" Q_DECL_EXPORT
void ritual_ZN6Spacer19setSizeHintPropertyERK5QSize(
    Spacer *self,
    const QSize *s) {
  self->setSizeHintProperty(*s);
}

//  QSizePolicy::Policy Spacer::sizeType() const
extern "C" Q_DECL_EXPORT
QSizePolicy::Policy ritual_ZNK6Spacer8sizeTypeEv(const Spacer *self) {
  return self->sizeType();
}

//  void Spacer::setSizeType(QSizePolicy::Policy t)
extern "C" Q_DECL_EXPORT
void ritual_ZN6Spacer11setSizeTypeEN11QSizePolicy6PolicyE(
    Spacer *self,
    QSizePolicy::Policy t) {
  self->setSizeType(t);
}

//  Qt::Alignment Spacer::alignment() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK6Spacer9alignmentEv(const Spacer *self) {
  return static_cast<int>(self->alignment().toInt());
}

//  Qt::Orientation Spacer::orientation() const
extern "C" Q_DECL_EXPORT
Qt::Orientation ritual_ZNK6Spacer11orientationEv(const Spacer *self) {
  return self->orientation();
}

//  void Spacer::setOrientation(Qt::Orientation o)
extern "C" Q_DECL_EXPORT
void ritual_ZN6Spacer14setOrientationEN2Qt11OrientationE(
    Spacer *self,
    Qt::Orientation o) {
  self->setOrientation(o);
}

//  void Spacer::setInteractiveMode(bool b)
extern "C" Q_DECL_EXPORT
void ritual_ZN6Spacer18setInteractiveModeEb(Spacer *self, bool b) {
  self->setInteractiveMode(b);
}

//  bool Spacer::event(QEvent *e)
extern "C" Q_DECL_EXPORT
bool ritual_ZN6Spacer5eventEP6QEvent(Spacer *self, QEvent *e) {
  return self->event(e);
}

//  void Spacer::paintEvent(QPaintEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_ZN6Spacer10paintEventEP11QPaintEvent(
    Spacer *self,
    QPaintEvent *e) {
  self->paintEvent(e);
}

//  void Spacer::resizeEvent(QResizeEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_ZN6Spacer11resizeEventEP12QResizeEvent(
    Spacer *self,
    QResizeEvent *e) {
  self->resizeEvent(e);
}

//  void Spacer::updateMask()
extern "C" Q_DECL_EXPORT
void ritual_ZN6Spacer10updateMaskEv(Spacer *self) {
  self->updateMask();
}

//  bool Spacer::isInLayout() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK6Spacer10isInLayoutEv(const Spacer *self) {
  return self->isInLayout();
}

//  void Spacer::updateToolTip()
extern "C" Q_DECL_EXPORT
void ritual_ZN6Spacer13updateToolTipEv(Spacer *self) {
  self->updateToolTip();
}

//  QSize Spacer::sizeHint() const
extern "C" Q_DECL_EXPORT
QSize *ritual_own_ZNK6Spacer8sizeHintEv(const Spacer *self) {
  return new QSize(self->Spacer::sizeHint());
}

//  bool Spacer::event(QEvent *e)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN6Spacer5eventEP6QEvent(Spacer *self, QEvent *e) {
  return self->Spacer::event(e);
}

//  void Spacer::paintEvent(QPaintEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN6Spacer10paintEventEP11QPaintEvent(
    Spacer *self,
    QPaintEvent *e) {
  static_cast<OwnSpacer *>(self)->OwnSpacer::paintEvent(e);
}

//  void Spacer::resizeEvent(QResizeEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN6Spacer11resizeEventEP12QResizeEvent(
    Spacer *self,
    QResizeEvent *e) {
  static_cast<OwnSpacer *>(self)->OwnSpacer::resizeEvent(e);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member const QSize Spacer::m_SizeOffset
extern "C" Q_DECL_EXPORT
QSize *ritual_get_6Spacer12m_SizeOffset(Spacer *self) {
  return new QSize(self->m_SizeOffset);
}

//  reads the data member QDesignerFormWindowInterface * Spacer::m_formWindow
extern "C" Q_DECL_EXPORT
QDesignerFormWindowInterface *ritual_get_6Spacer12m_formWindow(
    Spacer *self) {
  return self->m_formWindow;
}

//  writes the data member QDesignerFormWindowInterface *
//      Spacer::m_formWindow
extern "C" Q_DECL_EXPORT
void ritual_set_6Spacer12m_formWindow(
    Spacer *self,
    QDesignerFormWindowInterface *value) {
  self->m_formWindow = value;
}

//  reads the data member Qt::Orientation Spacer::m_orientation
extern "C" Q_DECL_EXPORT
Qt::Orientation ritual_get_6Spacer13m_orientation(Spacer *self) {
  return self->m_orientation;
}

//  writes the data member Qt::Orientation Spacer::m_orientation
extern "C" Q_DECL_EXPORT
void ritual_set_6Spacer13m_orientation(Spacer *self, Qt::Orientation value) {
  self->m_orientation = value;
}

//  reads the data member bool Spacer::m_interactive
extern "C" Q_DECL_EXPORT
bool ritual_get_6Spacer13m_interactive(Spacer *self) {
  return self->m_interactive;
}

//  writes the data member bool Spacer::m_interactive
extern "C" Q_DECL_EXPORT
void ritual_set_6Spacer13m_interactive(Spacer *self, bool value) {
  self->m_interactive = value;
}

//  reads the data member LayoutState Spacer::m_layoutState
extern "C" Q_DECL_EXPORT
Spacer::LayoutState ritual_get_6Spacer13m_layoutState(Spacer *self) {
  return self->m_layoutState;
}

//  writes the data member LayoutState Spacer::m_layoutState
extern "C" Q_DECL_EXPORT
void ritual_set_6Spacer13m_layoutState(
    Spacer *self,
    Spacer::LayoutState value) {
  self->m_layoutState = value;
}

//  reads the data member QSize Spacer::m_sizeHint
extern "C" Q_DECL_EXPORT
QSize *ritual_get_6Spacer10m_sizeHint(Spacer *self) {
  return &self->m_sizeHint;
}

//  writes the data member QSize Spacer::m_sizeHint
extern "C" Q_DECL_EXPORT
void ritual_set_6Spacer10m_sizeHint(Spacer *self, const QSize *value) {
  self->m_sizeHint = *value;
}
