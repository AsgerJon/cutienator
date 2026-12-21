//  Written by hand on 2026-12-21 by tmp/keep/eldritch/dom/dom_script.py
//  (his word "script"): the rituals of DomLayoutItem, a class of Qt
//  Designer's private header 'ui4_p.h', which QFormBuilder hands to
//  a program; see bin/dev_tooling/by_hand.txt.
#include <QtCore/qlist.h>
#include <QtCore/qstring.h>
#include <QtCore/qstringlist.h>
#include <QtCore/qxmlstream.h>
#include <QtDesigner/private/ui4_p.h>

//  DomLayoutItem::DomLayoutItem()
extern "C" Q_DECL_EXPORT
DomLayoutItem *ritual_cute_dom_layout_item_new() {
  return new DomLayoutItem();
}

//  DomLayoutItem::~DomLayoutItem()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_layout_item_delete(DomLayoutItem *self) {
  delete self;
}

//  void DomLayoutItem::read(QXmlStreamReader &reader)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_layout_item_read(
    DomLayoutItem *self,
    QXmlStreamReader *reader) {
  self->read(*reader);
}

//  void DomLayoutItem::write(QXmlStreamWriter &writer, const QString &tagName = QString()) const
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_layout_item_write(
    const DomLayoutItem *self,
    QXmlStreamWriter *writer,
    const QString *tagName) {
  self->write(*writer, *tagName);
}

//  bool DomLayoutItem::hasAttributeRow() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_layout_item_hasAttributeRow(const DomLayoutItem *self) {
  return self->hasAttributeRow();
}

//  int DomLayoutItem::attributeRow() const
extern "C" Q_DECL_EXPORT
int ritual_cute_dom_layout_item_attributeRow(const DomLayoutItem *self) {
  return self->attributeRow();
}

//  void DomLayoutItem::setAttributeRow(int a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_layout_item_setAttributeRow(
    DomLayoutItem *self,
    int a) {
  self->setAttributeRow(a);
}

//  void DomLayoutItem::clearAttributeRow()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_layout_item_clearAttributeRow(DomLayoutItem *self) {
  self->clearAttributeRow();
}

//  bool DomLayoutItem::hasAttributeColumn() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_layout_item_hasAttributeColumn(
    const DomLayoutItem *self) {
  return self->hasAttributeColumn();
}

//  int DomLayoutItem::attributeColumn() const
extern "C" Q_DECL_EXPORT
int ritual_cute_dom_layout_item_attributeColumn(const DomLayoutItem *self) {
  return self->attributeColumn();
}

//  void DomLayoutItem::setAttributeColumn(int a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_layout_item_setAttributeColumn(
    DomLayoutItem *self,
    int a) {
  self->setAttributeColumn(a);
}

//  void DomLayoutItem::clearAttributeColumn()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_layout_item_clearAttributeColumn(DomLayoutItem *self) {
  self->clearAttributeColumn();
}

//  bool DomLayoutItem::hasAttributeRowSpan() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_layout_item_hasAttributeRowSpan(
    const DomLayoutItem *self) {
  return self->hasAttributeRowSpan();
}

//  int DomLayoutItem::attributeRowSpan() const
extern "C" Q_DECL_EXPORT
int ritual_cute_dom_layout_item_attributeRowSpan(const DomLayoutItem *self) {
  return self->attributeRowSpan();
}

//  void DomLayoutItem::setAttributeRowSpan(int a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_layout_item_setAttributeRowSpan(
    DomLayoutItem *self,
    int a) {
  self->setAttributeRowSpan(a);
}

//  void DomLayoutItem::clearAttributeRowSpan()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_layout_item_clearAttributeRowSpan(DomLayoutItem *self) {
  self->clearAttributeRowSpan();
}

//  bool DomLayoutItem::hasAttributeColSpan() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_layout_item_hasAttributeColSpan(
    const DomLayoutItem *self) {
  return self->hasAttributeColSpan();
}

//  int DomLayoutItem::attributeColSpan() const
extern "C" Q_DECL_EXPORT
int ritual_cute_dom_layout_item_attributeColSpan(const DomLayoutItem *self) {
  return self->attributeColSpan();
}

//  void DomLayoutItem::setAttributeColSpan(int a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_layout_item_setAttributeColSpan(
    DomLayoutItem *self,
    int a) {
  self->setAttributeColSpan(a);
}

//  void DomLayoutItem::clearAttributeColSpan()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_layout_item_clearAttributeColSpan(DomLayoutItem *self) {
  self->clearAttributeColSpan();
}

//  bool DomLayoutItem::hasAttributeAlignment() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_layout_item_hasAttributeAlignment(
    const DomLayoutItem *self) {
  return self->hasAttributeAlignment();
}

//  QString DomLayoutItem::attributeAlignment() const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_dom_layout_item_attributeAlignment(
    const DomLayoutItem *self) {
  return new QString(self->attributeAlignment());
}

//  void DomLayoutItem::setAttributeAlignment(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_layout_item_setAttributeAlignment(
    DomLayoutItem *self,
    const QString *a) {
  self->setAttributeAlignment(*a);
}

//  void DomLayoutItem::clearAttributeAlignment()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_layout_item_clearAttributeAlignment(
    DomLayoutItem *self) {
  self->clearAttributeAlignment();
}

//  Kind DomLayoutItem::kind() const
extern "C" Q_DECL_EXPORT
int ritual_cute_dom_layout_item_kind(const DomLayoutItem *self) {
  return int(self->kind());
}

//  DomWidget * DomLayoutItem::elementWidget() const
extern "C" Q_DECL_EXPORT
DomWidget *ritual_cute_dom_layout_item_elementWidget(
    const DomLayoutItem *self) {
  return self->elementWidget();
}

//  DomWidget * DomLayoutItem::takeElementWidget()
extern "C" Q_DECL_EXPORT
DomWidget *ritual_cute_dom_layout_item_takeElementWidget(
    DomLayoutItem *self) {
  return self->takeElementWidget();
}

//  void DomLayoutItem::setElementWidget(DomWidget *a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_layout_item_setElementWidget(
    DomLayoutItem *self,
    DomWidget *a) {
  self->setElementWidget(a);
}

//  DomLayout * DomLayoutItem::elementLayout() const
extern "C" Q_DECL_EXPORT
DomLayout *ritual_cute_dom_layout_item_elementLayout(
    const DomLayoutItem *self) {
  return self->elementLayout();
}

//  DomLayout * DomLayoutItem::takeElementLayout()
extern "C" Q_DECL_EXPORT
DomLayout *ritual_cute_dom_layout_item_takeElementLayout(
    DomLayoutItem *self) {
  return self->takeElementLayout();
}

//  void DomLayoutItem::setElementLayout(DomLayout *a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_layout_item_setElementLayout(
    DomLayoutItem *self,
    DomLayout *a) {
  self->setElementLayout(a);
}

//  DomSpacer * DomLayoutItem::elementSpacer() const
extern "C" Q_DECL_EXPORT
DomSpacer *ritual_cute_dom_layout_item_elementSpacer(
    const DomLayoutItem *self) {
  return self->elementSpacer();
}

//  DomSpacer * DomLayoutItem::takeElementSpacer()
extern "C" Q_DECL_EXPORT
DomSpacer *ritual_cute_dom_layout_item_takeElementSpacer(
    DomLayoutItem *self) {
  return self->takeElementSpacer();
}

//  void DomLayoutItem::setElementSpacer(DomSpacer *a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_layout_item_setElementSpacer(
    DomLayoutItem *self,
    DomSpacer *a) {
  self->setElementSpacer(a);
}
