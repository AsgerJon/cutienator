//  Written by hand on 2026-12-21 by tmp/keep/eldritch/dom/dom_script.py
//  (his word "script"): the rituals of DomColorGroup, a class of Qt
//  Designer's private header 'ui4_p.h', which QFormBuilder hands to
//  a program; see bin/dev_tooling/by_hand.txt.
#include <QtCore/qlist.h>
#include <QtCore/qstring.h>
#include <QtCore/qstringlist.h>
#include <QtCore/qxmlstream.h>
#include <QtDesigner/private/ui4_p.h>

//  DomColorGroup::DomColorGroup()
extern "C" Q_DECL_EXPORT
DomColorGroup *ritual_cute_dom_color_group_new() {
  return new DomColorGroup();
}

//  DomColorGroup::~DomColorGroup()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_color_group_delete(DomColorGroup *self) {
  delete self;
}

//  void DomColorGroup::read(QXmlStreamReader &reader)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_color_group_read(
    DomColorGroup *self,
    QXmlStreamReader *reader) {
  self->read(*reader);
}

//  void DomColorGroup::write(QXmlStreamWriter &writer, const QString &tagName = QString()) const
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_color_group_write(
    const DomColorGroup *self,
    QXmlStreamWriter *writer,
    const QString *tagName) {
  self->write(*writer, *tagName);
}

//  QList<DomColorRole *> DomColorGroup::elementColorRole() const: how many
extern "C" Q_DECL_EXPORT
int ritual_cute_dom_color_group_elementColorRole_count(
    const DomColorGroup *self) {
  return int(self->elementColorRole().size());
}

//  QList<DomColorRole *> DomColorGroup::elementColorRole() const: one of them
extern "C" Q_DECL_EXPORT
DomColorRole *ritual_cute_dom_color_group_elementColorRole_at(
    const DomColorGroup *self,
    int place) {
  const QList<DomColorRole *> list = self->elementColorRole();
  if (place < 0 || place >= list.size()) return nullptr;
  return list.at(place);
}

//  void DomColorGroup::setElementColorRole(const QList<DomColorRole *> &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_color_group_setElementColorRole(
    DomColorGroup *self,
    DomColorRole *const *items,
    int count) {
  QList<DomColorRole *> list;
  list.reserve(count);
  for (int place = 0; place < count; ++place)
    list.append(items[place]);
  self->setElementColorRole(list);
}

//  QList<DomColor *> DomColorGroup::elementColor() const: how many
extern "C" Q_DECL_EXPORT
int ritual_cute_dom_color_group_elementColor_count(
    const DomColorGroup *self) {
  return int(self->elementColor().size());
}

//  QList<DomColor *> DomColorGroup::elementColor() const: one of them
extern "C" Q_DECL_EXPORT
DomColor *ritual_cute_dom_color_group_elementColor_at(
    const DomColorGroup *self,
    int place) {
  const QList<DomColor *> list = self->elementColor();
  if (place < 0 || place >= list.size()) return nullptr;
  return list.at(place);
}

//  void DomColorGroup::setElementColor(const QList<DomColor *> &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_color_group_setElementColor(
    DomColorGroup *self,
    DomColor *const *items,
    int count) {
  QList<DomColor *> list;
  list.reserve(count);
  for (int place = 0; place < count; ++place)
    list.append(items[place]);
  self->setElementColor(list);
}
