//  Written by hand on 2026-12-21 by tmp/keep/eldritch/dom/dom_script.py
//  (his word "script"): the rituals of DomDesignerData, a class of Qt
//  Designer's private header 'ui4_p.h', which QFormBuilder hands to
//  a program; see bin/dev_tooling/by_hand.txt.
#include <QtCore/qlist.h>
#include <QtCore/qstring.h>
#include <QtCore/qstringlist.h>
#include <QtCore/qxmlstream.h>
#include <QtDesigner/private/ui4_p.h>

//  DomDesignerData::DomDesignerData()
extern "C" Q_DECL_EXPORT
DomDesignerData *ritual_cute_dom_designer_data_new() {
  return new DomDesignerData();
}

//  DomDesignerData::~DomDesignerData()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_designer_data_delete(DomDesignerData *self) {
  delete self;
}

//  void DomDesignerData::read(QXmlStreamReader &reader)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_designer_data_read(
    DomDesignerData *self,
    QXmlStreamReader *reader) {
  self->read(*reader);
}

//  void DomDesignerData::write(QXmlStreamWriter &writer, const QString &tagName = QString()) const
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_designer_data_write(
    const DomDesignerData *self,
    QXmlStreamWriter *writer,
    const QString *tagName) {
  self->write(*writer, *tagName);
}

//  QList<DomProperty *> DomDesignerData::elementProperty() const: how many
extern "C" Q_DECL_EXPORT
int ritual_cute_dom_designer_data_elementProperty_count(
    const DomDesignerData *self) {
  return int(self->elementProperty().size());
}

//  QList<DomProperty *> DomDesignerData::elementProperty() const: one of them
extern "C" Q_DECL_EXPORT
DomProperty *ritual_cute_dom_designer_data_elementProperty_at(
    const DomDesignerData *self,
    int place) {
  const QList<DomProperty *> list = self->elementProperty();
  if (place < 0 || place >= list.size()) return nullptr;
  return list.at(place);
}

//  void DomDesignerData::setElementProperty(const QList<DomProperty *> &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_designer_data_setElementProperty(
    DomDesignerData *self,
    DomProperty *const *items,
    int count) {
  QList<DomProperty *> list;
  list.reserve(count);
  for (int place = 0; place < count; ++place)
    list.append(items[place]);
  self->setElementProperty(list);
}
