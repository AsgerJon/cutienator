//  Written by hand on 2026-12-21 by tmp/keep/eldritch/dom/dom_script.py
//  (his word "script"): the rituals of DomCustomWidget, a class of Qt
//  Designer's private header 'ui4_p.h', which QFormBuilder hands to
//  a program; see bin/dev_tooling/by_hand.txt.
#include <QtCore/qlist.h>
#include <QtCore/qstring.h>
#include <QtCore/qstringlist.h>
#include <QtCore/qxmlstream.h>
#include <QtDesigner/private/ui4_p.h>

//  DomCustomWidget::DomCustomWidget()
extern "C" Q_DECL_EXPORT
DomCustomWidget *ritual_cute_dom_custom_widget_new() {
  return new DomCustomWidget();
}

//  DomCustomWidget::~DomCustomWidget()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_custom_widget_delete(DomCustomWidget *self) {
  delete self;
}

//  void DomCustomWidget::read(QXmlStreamReader &reader)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_custom_widget_read(
    DomCustomWidget *self,
    QXmlStreamReader *reader) {
  self->read(*reader);
}

//  void DomCustomWidget::write(QXmlStreamWriter &writer, const QString &tagName = QString()) const
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_custom_widget_write(
    const DomCustomWidget *self,
    QXmlStreamWriter *writer,
    const QString *tagName) {
  self->write(*writer, *tagName);
}

//  QString DomCustomWidget::elementClass() const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_dom_custom_widget_elementClass(
    const DomCustomWidget *self) {
  return new QString(self->elementClass());
}

//  void DomCustomWidget::setElementClass(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_custom_widget_setElementClass(
    DomCustomWidget *self,
    const QString *a) {
  self->setElementClass(*a);
}

//  bool DomCustomWidget::hasElementClass() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_custom_widget_hasElementClass(
    const DomCustomWidget *self) {
  return self->hasElementClass();
}

//  void DomCustomWidget::clearElementClass()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_custom_widget_clearElementClass(DomCustomWidget *self) {
  self->clearElementClass();
}

//  QString DomCustomWidget::elementExtends() const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_dom_custom_widget_elementExtends(
    const DomCustomWidget *self) {
  return new QString(self->elementExtends());
}

//  void DomCustomWidget::setElementExtends(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_custom_widget_setElementExtends(
    DomCustomWidget *self,
    const QString *a) {
  self->setElementExtends(*a);
}

//  bool DomCustomWidget::hasElementExtends() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_custom_widget_hasElementExtends(
    const DomCustomWidget *self) {
  return self->hasElementExtends();
}

//  void DomCustomWidget::clearElementExtends()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_custom_widget_clearElementExtends(
    DomCustomWidget *self) {
  self->clearElementExtends();
}

//  DomHeader * DomCustomWidget::elementHeader() const
extern "C" Q_DECL_EXPORT
DomHeader *ritual_cute_dom_custom_widget_elementHeader(
    const DomCustomWidget *self) {
  return self->elementHeader();
}

//  DomHeader * DomCustomWidget::takeElementHeader()
extern "C" Q_DECL_EXPORT
DomHeader *ritual_cute_dom_custom_widget_takeElementHeader(
    DomCustomWidget *self) {
  return self->takeElementHeader();
}

//  void DomCustomWidget::setElementHeader(DomHeader *a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_custom_widget_setElementHeader(
    DomCustomWidget *self,
    DomHeader *a) {
  self->setElementHeader(a);
}

//  bool DomCustomWidget::hasElementHeader() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_custom_widget_hasElementHeader(
    const DomCustomWidget *self) {
  return self->hasElementHeader();
}

//  void DomCustomWidget::clearElementHeader()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_custom_widget_clearElementHeader(
    DomCustomWidget *self) {
  self->clearElementHeader();
}

//  DomSize * DomCustomWidget::elementSizeHint() const
extern "C" Q_DECL_EXPORT
DomSize *ritual_cute_dom_custom_widget_elementSizeHint(
    const DomCustomWidget *self) {
  return self->elementSizeHint();
}

//  DomSize * DomCustomWidget::takeElementSizeHint()
extern "C" Q_DECL_EXPORT
DomSize *ritual_cute_dom_custom_widget_takeElementSizeHint(
    DomCustomWidget *self) {
  return self->takeElementSizeHint();
}

//  void DomCustomWidget::setElementSizeHint(DomSize *a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_custom_widget_setElementSizeHint(
    DomCustomWidget *self,
    DomSize *a) {
  self->setElementSizeHint(a);
}

//  bool DomCustomWidget::hasElementSizeHint() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_custom_widget_hasElementSizeHint(
    const DomCustomWidget *self) {
  return self->hasElementSizeHint();
}

//  void DomCustomWidget::clearElementSizeHint()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_custom_widget_clearElementSizeHint(
    DomCustomWidget *self) {
  self->clearElementSizeHint();
}

//  QString DomCustomWidget::elementAddPageMethod() const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_dom_custom_widget_elementAddPageMethod(
    const DomCustomWidget *self) {
  return new QString(self->elementAddPageMethod());
}

//  void DomCustomWidget::setElementAddPageMethod(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_custom_widget_setElementAddPageMethod(
    DomCustomWidget *self,
    const QString *a) {
  self->setElementAddPageMethod(*a);
}

//  bool DomCustomWidget::hasElementAddPageMethod() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_custom_widget_hasElementAddPageMethod(
    const DomCustomWidget *self) {
  return self->hasElementAddPageMethod();
}

//  void DomCustomWidget::clearElementAddPageMethod()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_custom_widget_clearElementAddPageMethod(
    DomCustomWidget *self) {
  self->clearElementAddPageMethod();
}

//  int DomCustomWidget::elementContainer() const
extern "C" Q_DECL_EXPORT
int ritual_cute_dom_custom_widget_elementContainer(
    const DomCustomWidget *self) {
  return self->elementContainer();
}

//  void DomCustomWidget::setElementContainer(int a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_custom_widget_setElementContainer(
    DomCustomWidget *self,
    int a) {
  self->setElementContainer(a);
}

//  bool DomCustomWidget::hasElementContainer() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_custom_widget_hasElementContainer(
    const DomCustomWidget *self) {
  return self->hasElementContainer();
}

//  void DomCustomWidget::clearElementContainer()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_custom_widget_clearElementContainer(
    DomCustomWidget *self) {
  self->clearElementContainer();
}

//  QString DomCustomWidget::elementPixmap() const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_dom_custom_widget_elementPixmap(
    const DomCustomWidget *self) {
  return new QString(self->elementPixmap());
}

//  void DomCustomWidget::setElementPixmap(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_custom_widget_setElementPixmap(
    DomCustomWidget *self,
    const QString *a) {
  self->setElementPixmap(*a);
}

//  bool DomCustomWidget::hasElementPixmap() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_custom_widget_hasElementPixmap(
    const DomCustomWidget *self) {
  return self->hasElementPixmap();
}

//  void DomCustomWidget::clearElementPixmap()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_custom_widget_clearElementPixmap(
    DomCustomWidget *self) {
  self->clearElementPixmap();
}

//  DomSlots * DomCustomWidget::elementSlots() const
extern "C" Q_DECL_EXPORT
DomSlots *ritual_cute_dom_custom_widget_elementSlots(
    const DomCustomWidget *self) {
  return self->elementSlots();
}

//  DomSlots * DomCustomWidget::takeElementSlots()
extern "C" Q_DECL_EXPORT
DomSlots *ritual_cute_dom_custom_widget_takeElementSlots(
    DomCustomWidget *self) {
  return self->takeElementSlots();
}

//  void DomCustomWidget::setElementSlots(DomSlots *a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_custom_widget_setElementSlots(
    DomCustomWidget *self,
    DomSlots *a) {
  self->setElementSlots(a);
}

//  bool DomCustomWidget::hasElementSlots() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_custom_widget_hasElementSlots(
    const DomCustomWidget *self) {
  return self->hasElementSlots();
}

//  void DomCustomWidget::clearElementSlots()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_custom_widget_clearElementSlots(DomCustomWidget *self) {
  self->clearElementSlots();
}

//  DomPropertySpecifications * DomCustomWidget::elementPropertyspecifications() const
extern "C" Q_DECL_EXPORT
DomPropertySpecifications *ritual_cute_dom_custom_widget_elementPropertyspecifications(
    const DomCustomWidget *self) {
  return self->elementPropertyspecifications();
}

//  DomPropertySpecifications * DomCustomWidget::takeElementPropertyspecifications()
extern "C" Q_DECL_EXPORT
DomPropertySpecifications *ritual_cute_dom_custom_widget_takeElementPropertyspecifications(
    DomCustomWidget *self) {
  return self->takeElementPropertyspecifications();
}

//  void DomCustomWidget::setElementPropertyspecifications(DomPropertySpecifications *a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_custom_widget_setElementPropertyspecifications(
    DomCustomWidget *self,
    DomPropertySpecifications *a) {
  self->setElementPropertyspecifications(a);
}

//  bool DomCustomWidget::hasElementPropertyspecifications() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_custom_widget_hasElementPropertyspecifications(
    const DomCustomWidget *self) {
  return self->hasElementPropertyspecifications();
}

//  void DomCustomWidget::clearElementPropertyspecifications()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_custom_widget_clearElementPropertyspecifications(
    DomCustomWidget *self) {
  self->clearElementPropertyspecifications();
}
