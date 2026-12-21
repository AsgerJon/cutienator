//  Written by hand on 2026-12-21 by tmp/keep/eldritch/dom/dom_script.py
//  (his word "script"): the rituals of DomButtonGroups, a class of Qt
//  Designer's private header 'ui4_p.h', which QFormBuilder hands to
//  a program; see bin/dev_tooling/by_hand.txt.
#include <QtCore/qlist.h>
#include <QtCore/qstring.h>
#include <QtCore/qstringlist.h>
#include <QtCore/qxmlstream.h>
#include <QtDesigner/private/ui4_p.h>

//  DomButtonGroups::DomButtonGroups()
extern "C" Q_DECL_EXPORT
DomButtonGroups *ritual_cute_dom_button_groups_new() {
  return new DomButtonGroups();
}

//  DomButtonGroups::~DomButtonGroups()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_button_groups_delete(DomButtonGroups *self) {
  delete self;
}

//  void DomButtonGroups::read(QXmlStreamReader &reader)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_button_groups_read(
    DomButtonGroups *self,
    QXmlStreamReader *reader) {
  self->read(*reader);
}

//  void DomButtonGroups::write(QXmlStreamWriter &writer, const QString &tagName = QString()) const
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_button_groups_write(
    const DomButtonGroups *self,
    QXmlStreamWriter *writer,
    const QString *tagName) {
  self->write(*writer, *tagName);
}

//  QList<DomButtonGroup *> DomButtonGroups::elementButtonGroup() const: how many
extern "C" Q_DECL_EXPORT
int ritual_cute_dom_button_groups_elementButtonGroup_count(
    const DomButtonGroups *self) {
  return int(self->elementButtonGroup().size());
}

//  QList<DomButtonGroup *> DomButtonGroups::elementButtonGroup() const: one of them
extern "C" Q_DECL_EXPORT
DomButtonGroup *ritual_cute_dom_button_groups_elementButtonGroup_at(
    const DomButtonGroups *self,
    int place) {
  const QList<DomButtonGroup *> list = self->elementButtonGroup();
  if (place < 0 || place >= list.size()) return nullptr;
  return list.at(place);
}

//  void DomButtonGroups::setElementButtonGroup(const QList<DomButtonGroup *> &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_button_groups_setElementButtonGroup(
    DomButtonGroups *self,
    DomButtonGroup *const *items,
    int count) {
  QList<DomButtonGroup *> list;
  list.reserve(count);
  for (int place = 0; place < count; ++place)
    list.append(items[place]);
  self->setElementButtonGroup(list);
}
