//  Written by hand on 2026-12-21 by tmp/keep/eldritch/dom/dom_script.py
//  (his word "script"): the rituals of DomWidget, a class of Qt
//  Designer's private header 'ui4_p.h', which QFormBuilder hands to
//  a program; see bin/dev_tooling/by_hand.txt.
#include <QtCore/qlist.h>
#include <QtCore/qstring.h>
#include <QtCore/qstringlist.h>
#include <QtCore/qxmlstream.h>
#include <QtDesigner/private/ui4_p.h>

//  DomWidget::DomWidget()
extern "C" Q_DECL_EXPORT
DomWidget *ritual_cute_dom_widget_new() {
  return new DomWidget();
}

//  DomWidget::~DomWidget()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_widget_delete(DomWidget *self) {
  delete self;
}

//  void DomWidget::read(QXmlStreamReader &reader)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_widget_read(DomWidget *self, QXmlStreamReader *reader) {
  self->read(*reader);
}

//  void DomWidget::write(QXmlStreamWriter &writer, const QString &tagName = QString()) const
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_widget_write(
    const DomWidget *self,
    QXmlStreamWriter *writer,
    const QString *tagName) {
  self->write(*writer, *tagName);
}

//  bool DomWidget::hasAttributeClass() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_widget_hasAttributeClass(const DomWidget *self) {
  return self->hasAttributeClass();
}

//  QString DomWidget::attributeClass() const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_dom_widget_attributeClass(const DomWidget *self) {
  return new QString(self->attributeClass());
}

//  void DomWidget::setAttributeClass(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_widget_setAttributeClass(
    DomWidget *self,
    const QString *a) {
  self->setAttributeClass(*a);
}

//  void DomWidget::clearAttributeClass()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_widget_clearAttributeClass(DomWidget *self) {
  self->clearAttributeClass();
}

//  bool DomWidget::hasAttributeName() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_widget_hasAttributeName(const DomWidget *self) {
  return self->hasAttributeName();
}

//  QString DomWidget::attributeName() const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_dom_widget_attributeName(const DomWidget *self) {
  return new QString(self->attributeName());
}

//  void DomWidget::setAttributeName(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_widget_setAttributeName(
    DomWidget *self,
    const QString *a) {
  self->setAttributeName(*a);
}

//  void DomWidget::clearAttributeName()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_widget_clearAttributeName(DomWidget *self) {
  self->clearAttributeName();
}

//  bool DomWidget::hasAttributeNative() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_widget_hasAttributeNative(const DomWidget *self) {
  return self->hasAttributeNative();
}

//  bool DomWidget::attributeNative() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_widget_attributeNative(const DomWidget *self) {
  return self->attributeNative();
}

//  void DomWidget::setAttributeNative(bool a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_widget_setAttributeNative(DomWidget *self, bool a) {
  self->setAttributeNative(a);
}

//  void DomWidget::clearAttributeNative()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_widget_clearAttributeNative(DomWidget *self) {
  self->clearAttributeNative();
}

//  QStringList DomWidget::elementClass() const
extern "C" Q_DECL_EXPORT
QStringList *ritual_cute_dom_widget_elementClass(const DomWidget *self) {
  return new QStringList(self->elementClass());
}

//  void DomWidget::setElementClass(const QStringList &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_widget_setElementClass(
    DomWidget *self,
    const QStringList *a) {
  self->setElementClass(*a);
}

//  QList<DomProperty *> DomWidget::elementProperty() const: how many
extern "C" Q_DECL_EXPORT
int ritual_cute_dom_widget_elementProperty_count(const DomWidget *self) {
  return int(self->elementProperty().size());
}

//  QList<DomProperty *> DomWidget::elementProperty() const: one of them
extern "C" Q_DECL_EXPORT
DomProperty *ritual_cute_dom_widget_elementProperty_at(
    const DomWidget *self,
    int place) {
  const QList<DomProperty *> list = self->elementProperty();
  if (place < 0 || place >= list.size()) return nullptr;
  return list.at(place);
}

//  void DomWidget::setElementProperty(const QList<DomProperty *> &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_widget_setElementProperty(
    DomWidget *self,
    DomProperty *const *items,
    int count) {
  QList<DomProperty *> list;
  list.reserve(count);
  for (int place = 0; place < count; ++place)
    list.append(items[place]);
  self->setElementProperty(list);
}

//  QList<DomProperty *> DomWidget::elementAttribute() const: how many
extern "C" Q_DECL_EXPORT
int ritual_cute_dom_widget_elementAttribute_count(const DomWidget *self) {
  return int(self->elementAttribute().size());
}

//  QList<DomProperty *> DomWidget::elementAttribute() const: one of them
extern "C" Q_DECL_EXPORT
DomProperty *ritual_cute_dom_widget_elementAttribute_at(
    const DomWidget *self,
    int place) {
  const QList<DomProperty *> list = self->elementAttribute();
  if (place < 0 || place >= list.size()) return nullptr;
  return list.at(place);
}

//  void DomWidget::setElementAttribute(const QList<DomProperty *> &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_widget_setElementAttribute(
    DomWidget *self,
    DomProperty *const *items,
    int count) {
  QList<DomProperty *> list;
  list.reserve(count);
  for (int place = 0; place < count; ++place)
    list.append(items[place]);
  self->setElementAttribute(list);
}

//  QList<DomRow *> DomWidget::elementRow() const: how many
extern "C" Q_DECL_EXPORT
int ritual_cute_dom_widget_elementRow_count(const DomWidget *self) {
  return int(self->elementRow().size());
}

//  QList<DomRow *> DomWidget::elementRow() const: one of them
extern "C" Q_DECL_EXPORT
DomRow *ritual_cute_dom_widget_elementRow_at(
    const DomWidget *self,
    int place) {
  const QList<DomRow *> list = self->elementRow();
  if (place < 0 || place >= list.size()) return nullptr;
  return list.at(place);
}

//  void DomWidget::setElementRow(const QList<DomRow *> &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_widget_setElementRow(
    DomWidget *self,
    DomRow *const *items,
    int count) {
  QList<DomRow *> list;
  list.reserve(count);
  for (int place = 0; place < count; ++place)
    list.append(items[place]);
  self->setElementRow(list);
}

//  QList<DomColumn *> DomWidget::elementColumn() const: how many
extern "C" Q_DECL_EXPORT
int ritual_cute_dom_widget_elementColumn_count(const DomWidget *self) {
  return int(self->elementColumn().size());
}

//  QList<DomColumn *> DomWidget::elementColumn() const: one of them
extern "C" Q_DECL_EXPORT
DomColumn *ritual_cute_dom_widget_elementColumn_at(
    const DomWidget *self,
    int place) {
  const QList<DomColumn *> list = self->elementColumn();
  if (place < 0 || place >= list.size()) return nullptr;
  return list.at(place);
}

//  void DomWidget::setElementColumn(const QList<DomColumn *> &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_widget_setElementColumn(
    DomWidget *self,
    DomColumn *const *items,
    int count) {
  QList<DomColumn *> list;
  list.reserve(count);
  for (int place = 0; place < count; ++place)
    list.append(items[place]);
  self->setElementColumn(list);
}

//  QList<DomItem *> DomWidget::elementItem() const: how many
extern "C" Q_DECL_EXPORT
int ritual_cute_dom_widget_elementItem_count(const DomWidget *self) {
  return int(self->elementItem().size());
}

//  QList<DomItem *> DomWidget::elementItem() const: one of them
extern "C" Q_DECL_EXPORT
DomItem *ritual_cute_dom_widget_elementItem_at(
    const DomWidget *self,
    int place) {
  const QList<DomItem *> list = self->elementItem();
  if (place < 0 || place >= list.size()) return nullptr;
  return list.at(place);
}

//  void DomWidget::setElementItem(const QList<DomItem *> &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_widget_setElementItem(
    DomWidget *self,
    DomItem *const *items,
    int count) {
  QList<DomItem *> list;
  list.reserve(count);
  for (int place = 0; place < count; ++place)
    list.append(items[place]);
  self->setElementItem(list);
}

//  QList<DomLayout *> DomWidget::elementLayout() const: how many
extern "C" Q_DECL_EXPORT
int ritual_cute_dom_widget_elementLayout_count(const DomWidget *self) {
  return int(self->elementLayout().size());
}

//  QList<DomLayout *> DomWidget::elementLayout() const: one of them
extern "C" Q_DECL_EXPORT
DomLayout *ritual_cute_dom_widget_elementLayout_at(
    const DomWidget *self,
    int place) {
  const QList<DomLayout *> list = self->elementLayout();
  if (place < 0 || place >= list.size()) return nullptr;
  return list.at(place);
}

//  void DomWidget::setElementLayout(const QList<DomLayout *> &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_widget_setElementLayout(
    DomWidget *self,
    DomLayout *const *items,
    int count) {
  QList<DomLayout *> list;
  list.reserve(count);
  for (int place = 0; place < count; ++place)
    list.append(items[place]);
  self->setElementLayout(list);
}

//  QList<DomWidget *> DomWidget::elementWidget() const: how many
extern "C" Q_DECL_EXPORT
int ritual_cute_dom_widget_elementWidget_count(const DomWidget *self) {
  return int(self->elementWidget().size());
}

//  QList<DomWidget *> DomWidget::elementWidget() const: one of them
extern "C" Q_DECL_EXPORT
DomWidget *ritual_cute_dom_widget_elementWidget_at(
    const DomWidget *self,
    int place) {
  const QList<DomWidget *> list = self->elementWidget();
  if (place < 0 || place >= list.size()) return nullptr;
  return list.at(place);
}

//  void DomWidget::setElementWidget(const QList<DomWidget *> &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_widget_setElementWidget(
    DomWidget *self,
    DomWidget *const *items,
    int count) {
  QList<DomWidget *> list;
  list.reserve(count);
  for (int place = 0; place < count; ++place)
    list.append(items[place]);
  self->setElementWidget(list);
}

//  QList<DomAction *> DomWidget::elementAction() const: how many
extern "C" Q_DECL_EXPORT
int ritual_cute_dom_widget_elementAction_count(const DomWidget *self) {
  return int(self->elementAction().size());
}

//  QList<DomAction *> DomWidget::elementAction() const: one of them
extern "C" Q_DECL_EXPORT
DomAction *ritual_cute_dom_widget_elementAction_at(
    const DomWidget *self,
    int place) {
  const QList<DomAction *> list = self->elementAction();
  if (place < 0 || place >= list.size()) return nullptr;
  return list.at(place);
}

//  void DomWidget::setElementAction(const QList<DomAction *> &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_widget_setElementAction(
    DomWidget *self,
    DomAction *const *items,
    int count) {
  QList<DomAction *> list;
  list.reserve(count);
  for (int place = 0; place < count; ++place)
    list.append(items[place]);
  self->setElementAction(list);
}

//  QList<DomActionGroup *> DomWidget::elementActionGroup() const: how many
extern "C" Q_DECL_EXPORT
int ritual_cute_dom_widget_elementActionGroup_count(const DomWidget *self) {
  return int(self->elementActionGroup().size());
}

//  QList<DomActionGroup *> DomWidget::elementActionGroup() const: one of them
extern "C" Q_DECL_EXPORT
DomActionGroup *ritual_cute_dom_widget_elementActionGroup_at(
    const DomWidget *self,
    int place) {
  const QList<DomActionGroup *> list = self->elementActionGroup();
  if (place < 0 || place >= list.size()) return nullptr;
  return list.at(place);
}

//  void DomWidget::setElementActionGroup(const QList<DomActionGroup *> &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_widget_setElementActionGroup(
    DomWidget *self,
    DomActionGroup *const *items,
    int count) {
  QList<DomActionGroup *> list;
  list.reserve(count);
  for (int place = 0; place < count; ++place)
    list.append(items[place]);
  self->setElementActionGroup(list);
}

//  QList<DomActionRef *> DomWidget::elementAddAction() const: how many
extern "C" Q_DECL_EXPORT
int ritual_cute_dom_widget_elementAddAction_count(const DomWidget *self) {
  return int(self->elementAddAction().size());
}

//  QList<DomActionRef *> DomWidget::elementAddAction() const: one of them
extern "C" Q_DECL_EXPORT
DomActionRef *ritual_cute_dom_widget_elementAddAction_at(
    const DomWidget *self,
    int place) {
  const QList<DomActionRef *> list = self->elementAddAction();
  if (place < 0 || place >= list.size()) return nullptr;
  return list.at(place);
}

//  void DomWidget::setElementAddAction(const QList<DomActionRef *> &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_widget_setElementAddAction(
    DomWidget *self,
    DomActionRef *const *items,
    int count) {
  QList<DomActionRef *> list;
  list.reserve(count);
  for (int place = 0; place < count; ++place)
    list.append(items[place]);
  self->setElementAddAction(list);
}

//  QStringList DomWidget::elementZOrder() const
extern "C" Q_DECL_EXPORT
QStringList *ritual_cute_dom_widget_elementZOrder(const DomWidget *self) {
  return new QStringList(self->elementZOrder());
}

//  void DomWidget::setElementZOrder(const QStringList &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_widget_setElementZOrder(
    DomWidget *self,
    const QStringList *a) {
  self->setElementZOrder(*a);
}
