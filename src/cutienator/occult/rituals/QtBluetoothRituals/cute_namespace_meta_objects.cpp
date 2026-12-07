//  Written by hand on 2026-12-06: the meta-object moc wrote for the
//  namespace of QtBluetooth that Qt marks Q_NAMESPACE and whose
//  meta-object Qt's library offers ('QBluetooth'), as RitualGenerator's
//  MetaTypeExpert writes it for a class Qt marks Q_GADGET. No ritual file of
//  a class holds these: a namespace has none. QMetaEnum.fromType and
//  QMetaObject.staticMetaObject stand on them.
//  'QBluezConst' was here too and is taken out by hand on 2026-12-07: the
//  four horsemen of db62a2bfa showed that its header, bluez_data_p.h, is
//  on Linux alone, and that no library of Qt offers its meta-object even
//  there.
#include <QtCore/qobjectdefs.h>
#include <QtBluetooth/qbluetooth.h>

//  the meta-object moc wrote for the namespace QBluetooth
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QBluetooth() {
  return &QBluetooth::staticMetaObject;
}
